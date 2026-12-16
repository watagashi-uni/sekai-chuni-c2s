"""Writes charts/<name>.c2s from PJSK's chart and songs/<name>.py.

  build.py                     every song that has a script
  build.py 0449_append ...     these; a song without a script yet only gets its JSON
  build.py --diff 0449_append  and every record that changed

A name is <music id, 4 digits>_<difficulty>. PJSK's chart is read from
.cache/scores/<name>.json; where that is missing it is made of <name>.sus there
with sus_to_json (https://github.com/watagashi-uni/Sekai-SUS-Parser), and the
.sus is asked for at `scores` in local.json, if that is set. Neither is
committed, and the charts are not: they hold the game's content.

With chuni-chart-rs (https://github.com/watagashi-uni/chuni-chart-rs) at
.cache/chuni-chart-rs, or where `chuni_chart_rs` in local.json says, each chart
is drawn into docs/charts as well, which is committed.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.request
from collections import Counter
from settings import CHARTS, NAME, PICTURES, ROOT, SCORES, SONGS, VERSIONS, digest, local

WEBP_MAX = 16383   # pixels a side


def original(name):
    """The path of PJSK's .sus."""
    out, conf = SCORES / f'{name}.sus', local()
    if out.exists(): return out
    if 'scores' not in conf: sys.exit(f'no {out.relative_to(ROOT)}; put it there, or set "scores" in local.json')
    music, difficulty = NAME.fullmatch(name).groups()
    # (Python's own name is turned away by some sites.)
    ask = urllib.request.Request(conf['scores'].format(id=music, difficulty=difficulty), headers={'User-Agent': 'c2s-build'})
    with urllib.request.urlopen(ask, timeout=60) as found: data = found.read()
    if b'#' not in data[:4096]: sys.exit(f'{name}: what came is no .sus')
    SCORES.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    return out


def score(name):
    """The path of PJSK's chart as JSON."""
    out = SCORES / f'{name}.json'
    if out.exists(): return out
    tool = ROOT / local().get('sus_to_json', '.cache/sus_to_json')
    if not tool.exists(): sys.exit(f'no {tool}: build sus_to_json (README) or set "sus_to_json" in local.json')
    subprocess.run([str(tool), str(original(name)), '-o', str(out)], check=True, stdout=subprocess.DEVNULL)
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


def picture(name):
    """Draws charts/<name>.c2s whole, unless the picture is of this version already."""
    chart, index = CHARTS / f'{name}.c2s', PICTURES / 'versions.json'
    drawn = json.loads(index.read_text()) if index.exists() else {}
    version, out = digest(chart.read_bytes()), PICTURES / f'{name}.webp'
    if drawn.get(name) == version and out.exists(): return
    tool = ROOT / local().get('chuni_chart_rs', '.cache/chuni-chart-rs')
    if not tool.exists(): print(f'  its picture is of another version: no {tool} to draw it with (README)'); return
    from PIL import Image
    PICTURES.mkdir(parents=True, exist_ok=True)
    part = CHARTS / f'{name}.png'
    subprocess.run([str(tool), 'render', str(chart), '-o', str(part)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with Image.open(part) as image:
        image = image.convert('RGB')
        # WebP holds at most 16383 pixels a side: a long medley is drawn wider, so it is made smaller
        if max(image.size) > WEBP_MAX:
            k = WEBP_MAX / max(image.size)
            image = image.resize((min(WEBP_MAX, round(image.width * k)), min(WEBP_MAX, round(image.height * k))), Image.LANCZOS)
        image.save(out, 'WEBP', lossless=True, method=6)
    part.unlink()
    index.write_text(json.dumps(dict(sorted({**drawn, name: version}.items())), indent=2) + '\n')
    print(f'  drew {out.relative_to(ROOT)}')


def build(name, show=False, draw=True):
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
    print(f'{name} {digest(new)} ' + ('new' if not old else 'unchanged' if old == new else 'changed'))
    for m, gone, come in changes(old.decode(), new.decode()) if old else ():
        print(f'  measure {m}: {len(gone)} records gone, {len(come)} new' if m >= 0 else '  header')
        if show: print('\n'.join([f'    - {r}' for r in gone] + [f'    + {r}' for r in come]).replace('\t', ' '))
    if draw: picture(name)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('names', nargs='*'); ap.add_argument('--diff', action='store_true', help='print the records that changed')
    ap.add_argument('--no-picture', action='store_true', help='leave docs/charts alone: for several people at once, each on songs of their own')
    a = ap.parse_args()
    for name in a.names or sorted(p.stem for p in SONGS.glob('*.py')):
        if not NAME.fullmatch(name): sys.exit(f'not <music id, 4 digits>_<difficulty>: {name}')
        build(name, a.diff, not a.no_picture)
