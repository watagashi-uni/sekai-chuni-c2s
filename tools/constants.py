"""The constants (定数) that go out with the charts, for the web player to show and to work its rating out with.

  constants.py            of every chart in charts/
  constants.py --list     and print them

What rate.py says, to one decimal. No official chart is longer than about rate.LONG seconds and rate.py rates longer
ones too low where much of them is easy (docs/rating.md): those count as their hardest stretch where that is more.

A chart takes seconds, so .cache/constants.json keeps them by the chart's version. A change to the code or to
rating.json makes all of them anew.
"""
import argparse
import hashlib
import json
import os
from concurrent.futures import ProcessPoolExecutor

from settings import CHARTS, ROOT, digest

CACHE = ROOT / '.cache/constants.json'
CODE = ('c2s.py', 'hands.py', 'fingers.py', 'patterns.py', 'strain.py', 'slow.py', 'scores.py', 'rate.py', 'rating.json')


def code():
    """The version of all that goes into a constant."""
    said = hashlib.sha256()
    for name in CODE: said.update((ROOT / 'tools' / name).read_bytes())
    return said.hexdigest()[:16]


def pick(r):
    """The constant to publish from what rate.rate() says."""
    return round(max(r['constant'], r['alone']['constant'] if r['alone'] else 0.0), 1)


def one(path):
    import rate   # (here, so that publish.py runs without it on another machine)
    chart, wrong = rate.opened(path)
    return None if wrong else pick(rate.rate(chart, rate.perform(chart)))


def constants(charts=CHARTS, cache=CACHE):
    """{name: constant} of the charts in a folder; one that cannot be rated is left out."""
    files = {path.stem: path for path in sorted(charts.glob('*.c2s'))}
    versions = {name: digest(path.read_bytes()) for name, path in files.items()}
    kept, now = {}, code()
    if cache.exists():
        found = json.loads(cache.read_text(encoding='utf-8'))
        if found['code'] == now: kept = found['charts']
    new = {versions[name]: path for name, path in files.items() if versions[name] not in kept}
    if new:
        with ProcessPoolExecutor(min(len(new), max(1, (os.cpu_count() or 2) - 1))) as pool:
            kept = {**kept, **dict(zip(new, pool.map(one, new.values(), chunksize=4)))}
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({'code': now, 'charts': kept}), encoding='utf-8')
    return {name: kept[version] for name, version in versions.items() if kept[version] is not None}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--list', action='store_true', help='print them, the highest first')
    args = parser.parse_args()
    found = constants()
    if args.list:
        for name, value in sorted(found.items(), key=lambda x: (-x[1], x[0])): print(f'{value:4.1f} {name}')
    print(len(found), 'charts')


if __name__ == '__main__':
    main()
