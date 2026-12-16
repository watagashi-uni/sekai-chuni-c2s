"""Writes charts/<name>.c2s from PJSK's chart and songs/<name>.py.

  build.py                     every song that has a script
  build.py 0449_append ...     these; a song without a script yet only gets its JSON
  build.py --diff 0449_append  and every record that changed

A name is <music id, 4 digits>_<difficulty>. PJSK's chart is read from
.cache/scores/<name>.json; where that is missing it is made of <name>.sus there
with sus_to_json (https://github.com/watagashi-uni/Sekai-SUS-Parser), and the
.sus is asked for at `scores` in local.json, if that is set. Neither is
committed, and the charts are not: they hold the game's content.
"""
import argparse
import os
import subprocess
import sys
import urllib.request
from collections import Counter
from settings import CHARTS, NAME, ROOT, SCORES, SONGS, VERSIONS, digest, local


def score(name):
    """The path of PJSK's chart as JSON."""
    out, sus = SCORES / f'{name}.json', SCORES / f'{name}.sus'
    if out.exists(): return out
    conf = local()
    SCORES.mkdir(parents=True, exist_ok=True)
    if not sus.exists():
        if 'scores' not in conf: sys.exit(f'no {out.relative_to(ROOT)} or .sus; put one there, or set "scores" in local.json')
        music, difficulty = NAME.fullmatch(name).groups()
        with urllib.request.urlopen(conf['scores'].format(id=music, difficulty=difficulty), timeout=60) as found: data = found.read()
        if b'#' not in data[:4096]: sys.exit(f'{name}: what came is no .sus')
        sus.write_bytes(data)
    tool = ROOT / conf.get('sus_to_json', '.cache/sus_to_json')
    if not tool.exists(): sys.exit(f'no {tool}: build sus_to_json (README) or set "sus_to_json" in local.json')
    subprocess.run([str(tool), str(sus), '-o', str(out)], check=True, stdout=subprocess.DEVNULL)
    return out


def changes(old, new):
    """[(measure, records gone, records new)] between two c2s texts."""
    a, b = Counter(old.splitlines()), Counter(new.splitlines())
    out = {}
    for rows, side in ((a - b, 0), (b - a, 1)):
        for row in rows.elements():
            p = row.split('\t')
            out.setdefault(int(p[1]) if len(p) > 2 and p[1].isdigit() else -1, ([], []))[side].append(row)
    return [(m, *out[m]) for m in sorted(out)]


def build(name, show=False):
    script, out = SONGS / f'{name}.py', CHARTS / f'{name}.c2s'
    source = score(name)
    if not script.exists():
        print(f'{source.relative_to(ROOT)} is there; no songs/{name}.py yet: start with draft.py')
        return
    old = out.read_bytes() if out.exists() else b''
    CHARTS.mkdir(exist_ok=True); VERSIONS.mkdir(parents=True, exist_ok=True)
    part = out.with_suffix('.part')
    subprocess.run([sys.executable, '-B', str(script), str(source), str(part)], check=True, env={**os.environ, 'PYTHONPATH': str(ROOT / 'tools')})
    part.replace(out)
    new = out.read_bytes()
    (VERSIONS / f'{name}.{digest(new)}.c2s').write_bytes(new)
    if old == new: print(f'{name} {digest(new)} unchanged'); return
    print(f'{name} {digest(new)} ' + ('changed' if old else 'new'))
    for m, gone, come in changes(old.decode(), new.decode()) if old else ():
        print(f'  measure {m}: {len(gone)} records gone, {len(come)} new' if m >= 0 else '  header')
        if show: print('\n'.join([f'    - {r}' for r in gone] + [f'    + {r}' for r in come]).replace('\t', ' '))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('names', nargs='*'); ap.add_argument('--diff', action='store_true', help='print the records that changed')
    a = ap.parse_args()
    for name in a.names or sorted(p.stem for p in SONGS.glob('*.py')):
        if not NAME.fullmatch(name): sys.exit(f'not <music id, 4 digits>_<difficulty>: {name}')
        build(name, a.diff)
