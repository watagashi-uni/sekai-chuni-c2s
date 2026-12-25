"""Publishes charts/ to an S3-compatible bucket, for the web player to read.

  publish.py --dry-run            what differs from the test folder's index
  publish.py                      everything that changed, to the test folder
  publish.py --only 0447_append   just these
  publish.py --release ...        to the production folder

--release takes only charts that are in the test folder in this very version.

A chart goes up as <folder>/<name>.<hash>.c2s (brotli, immutable) and is read
back; <folder>/version.json ({"v": 1, "charts": {name: hash}, "constants":
{name: 14.7}}) is written last, so nobody is told of a file that is not there.
The constants are those of constants.py, worked out here; a live chart in a
version that is not here keeps the one it has. Hashed files are never
overwritten or deleted: pages that hold an older index go on working.

`publish` in local.json says where (local.example.json): the two folders, and
`client`, module:function, which gives (a boto3 S3 client, the bucket's name)
and keeps the credentials to itself; `path` is put in front of sys.path for it.
With `host` all of this happens there, over ssh, with `python` of that machine:
the charts, their constants and this script go to a temporary folder that is removed again.
"""
import argparse
import importlib
import io
import json
import shlex
import subprocess
import sys
import tarfile

from settings import CHARTS, NAME, ROOT, digest, local

IMMUTABLE = 'public, max-age=31536000, immutable'


def connect(conf):
    if conf.get('path'): sys.path.insert(0, conf['path'])
    module, _, function = conf['client'].partition(':')
    return getattr(importlib.import_module(module), function)()


def constants():
    """{name: constant} of the charts here: as sent along by the machine that runs this over ssh, or worked out."""
    sent = ROOT / 'constants.json'
    if sent.exists(): return json.loads(sent.read_text(encoding='utf-8'))
    import constants as rated
    return rated.constants()


def over_there(conf, args):
    """Runs this script on conf['host'], on the charts here."""
    pack = io.BytesIO()
    with tarfile.open(fileobj=pack, mode='w:gz') as tar:
        for path in [ROOT / 'tools/publish.py', ROOT / 'tools/settings.py', *sorted(CHARTS.glob('*.c2s'))]: tar.add(path, path.relative_to(ROOT).as_posix())
        here = json.dumps({'publish': {k: v for k, v in conf.items() if k != 'host'}}).encode()
        for name, raw in (('local.json', here), ('constants.json', json.dumps(constants()).encode())):
            info = tarfile.TarInfo(name); info.size = len(raw); tar.addfile(info, io.BytesIO(raw))
    run = shlex.join([conf.get('python', 'python3'), '-B', 'tools/publish.py', *args])
    there = f'set -e; d=$(mktemp -d); trap \'rm -rf "$d"\' EXIT; cd "$d"; tar xzf -; {run}'
    return subprocess.run(['ssh', '-o', 'ConnectTimeout=10', conf['host'], there], input=pack.getvalue()).returncode


def status(error): return str(error.response.get('Error', {}).get('Code'))


def live_index(s3, bucket, prefix):
    """(charts, constants) of a folder as published."""
    import brotli
    try:
        found = s3.get_object(Bucket=bucket, Key=prefix + 'version.json')
    except s3.exceptions.NoSuchKey:
        return {}, {}
    body = found['Body'].read()
    index = json.loads(brotli.decompress(body) if found.get('ContentEncoding') == 'br' else body)
    return index['charts'], index.get('constants', {})


def exists(s3, bucket, key):
    try:
        s3.head_object(Bucket=bucket, Key=key)
        return True
    except s3.exceptions.ClientError as error:
        if status(error) in ('404', 'NoSuchKey', 'NotFound'): return False
        raise


def put(s3, bucket, key, raw, kind, cache):
    import brotli
    body = brotli.compress(raw, quality=11)
    s3.put_object(Bucket=bucket, Key=key, Body=body, ContentType=f'{kind}; charset=utf-8', ContentEncoding='br', CacheControl=cache)
    if s3.get_object(Bucket=bucket, Key=key)['Body'].read() != body: raise RuntimeError(f'read-back mismatch: {key}')
    return len(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--release', action='store_true', help='to the production folder, not the test folder')
    parser.add_argument('--only', help='comma-separated names (0447_append); the others stay as they are live')
    parser.add_argument('--allow-remove', action='store_true', help='take live charts that are not here out of the index')
    parser.add_argument('--dry-run', action='store_true', help='compare and report, upload nothing')
    args = parser.parse_args()
    conf = local().get('publish')
    if not conf: sys.exit('no "publish" in local.json (local.example.json)')
    if conf.get('host'): sys.exit(over_there(conf, sys.argv[1:]))
    publish(conf, args, CHARTS, constants())


def publish(conf, args, charts, rated):
    files = {path.stem: path.read_bytes() for path in sorted(charts.glob('*.c2s'))}
    wrong = [name for name in files if not NAME.fullmatch(name)]
    if wrong: sys.exit(f'not <music id>_<difficulty>.c2s: {", ".join(wrong)}')
    if not files: sys.exit(f'no charts in {charts}')
    local = {name: digest(raw) for name, raw in files.items()}

    s3, bucket = connect(conf)
    test = conf['test']
    prefix = conf['production'] if args.release else test
    live, known = live_index(s3, bucket, prefix)
    if args.only:
        wanted = [name.strip() for name in args.only.split(',') if name.strip()]
        missing = [name for name in wanted if name not in local]
        if missing: sys.exit(f'not in {charts}: {", ".join(missing)}')
        target = {**live, **{name: local[name] for name in wanted}}
    else:
        target = local
    dropped = sorted(set(live) - set(target))
    if dropped and not args.allow_remove: sys.exit(f'live but not here: {", ".join(dropped)}; --allow-remove takes them out')
    changed = sorted(name for name in target if live.get(name) != target[name])

    if args.release:
        tried, _ = live_index(s3, bucket, test)
        untried = [name for name in changed if tried.get(name) != target[name]]
        if untried: sys.exit(f'not on the test site in this version: {", ".join(untried)}; publish without --release first')

    # A constant is of one version of a chart: this one's, or the live one's where that is what stays.
    levels = {name: rated[name] if local.get(name) == version and name in rated else known.get(name) if live.get(name) == version else None
        for name, version in sorted(target.items())}
    levels = {name: value for name, value in levels.items() if value is not None}

    report = {'bucket': bucket, 'folder': prefix, 'live': len(live), 'target': len(target), 'changed': changed, 'dropped': dropped,
        'constants': len(levels), 'constantsChanged': sum(known.get(name) != levels.get(name) for name in {**known, **levels}), 'dryRun': args.dry_run}
    if not args.dry_run and (changed or dropped or levels != known):
        report['uploaded'] = report['bytes'] = 0
        for name in changed:
            key = f'{prefix}{name}.{target[name]}.c2s'
            if exists(s3, bucket, key): continue   # the same hash is the same chart
            report['bytes'] += put(s3, bucket, key, files[name], 'text/plain', IMMUTABLE)
            report['uploaded'] += 1
        index = json.dumps({'v': 1, 'charts': dict(sorted(target.items())), 'constants': levels}, separators=(',', ':')).encode()
        # Always asked for again (ETag, 304), so a new chart shows on the next load.
        put(s3, bucket, prefix + 'version.json', index, 'application/json', 'no-cache')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
