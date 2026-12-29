"""The notes at the places marked while playing.

  marks.py [list.txt] [--before 0.5] [--after 0.5]      the list copied from the player; stdin without a file

The list is what the web player's 标记 button copies:

  [0447 APPEND title] 专写谱 <version>
  M97.500 2:10.00 暂停 what was wrong

For each mark: what was said, and the chart's records around it, in measures. A
mark made while playing (边打边按) comes after what it is about, so it looks
further back. A list of another version of the chart is read in that version:
from .cache/versions, or from where charts are published (`published` in
local.json).
"""
import argparse
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from c2s import RES, load_c2s
from settings import CHARTS, VERSIONS, digest, local


def version(name, wanted):
    """(the chart's bytes, a remark) for the version the list was made on."""
    path = CHARTS / f'{name}.c2s'
    now = path.read_bytes() if path.exists() else b''
    if not wanted or digest(now) == wanted: return now, ''
    remark = f'as of version {wanted}; the chart has changed since'
    kept = VERSIONS / f'{name}.{wanted}.c2s'
    if kept.exists(): return kept.read_bytes(), remark
    if base := local().get('published'):   # brotli: curl undoes it
        old = subprocess.run(['curl', '-fsS', '--compressed', '--max-time', '30', f'{base.rstrip("/")}/{name}.{wanted}.c2s'], capture_output=True).stdout
        if digest(old) == wanted: return old, remark
    return now, f'version {wanted} is not known here: this is the chart as it is now'


def read(data):
    with tempfile.NamedTemporaryFile(suffix='.c2s') as file:
        file.write(data); file.flush()
        return load_c2s(file.name)


def near(chart, start, stop):
    at = lambda t: f'{t / RES:.3f}'
    rows = [(n.tick, f'{n.kind} {n.cell}+{n.width}{" " + n.air if n.air else ""}') for n in chart.notes if start <= n.tick <= stop]
    for l in chart.longs:
        if l.tick <= stop and l.last >= start:
            (a, w), (b, v) = l.points[0][1:3], l.points[-1][1:3]
            rows.append((l.tick, f'{l.kind} {a}+{w} .. {at(l.last)} {b}+{v}{" " + l.air if l.air else ""}'))
    for l in chart.lines:
        if l.points[0][0] <= stop and l.points[-1][0] >= start: rows.append((l.points[0][0], f'AIR line {l.points[0][1]}+{l.points[0][2]} .. {at(l.points[-1][0])} {l.points[-1][1]}+{l.points[-1][2]}'))
        rows += [(t, f'AIR ACTION {x:g}+{w:g} height {h:g}')
                 for t, x, w, h, action in l.points if action and start <= t <= stop]
    drawn = [z for z in chart.crushes if z.tick <= stop and z.tick + z.duration >= start]
    rows += [(t, f'AIR CRUSH {x:g}+{w:g} height {h:g}')
             for z in drawn for t, x, w, h in z.plates() if start <= t <= stop]
    ribbons = [z for z in drawn if not z.interval and z.color != 'NON']
    if ribbons: rows.append((min(z.tick for z in ribbons), f'{len(ribbons)} ribbon pieces, {"/".join(sorted({z.color for z in ribbons}))}'))
    return [f'    {at(t)} {text}' for t, text in sorted(rows)]


def main(text, before=0.5, after=0.5):
    chart = None
    for line in text.splitlines():
        if song := re.match(r'\[(?:(\d{4,}) )?(\S+) (.*)\] (\S+)(?: ([0-9a-f]{16}))?(.*)$', line.strip()):
            music, difficulty, title, kind, wanted, rest = song.groups()
            data, remark = version(f'{music}_{difficulty.lower()}', wanted) if music else (b'', '')
            chart = read(data) if data else None
            print(f'\n{line.strip()}' + (f'\n  ({remark})' if remark else '') + ('' if chart else '\n  (no such chart in charts/)'))
        elif mark := re.match(r'M(\d+(?:\.\d+)?) (\S+) (\S+)(.*)$', line.strip()):
            print(f'  {line.strip()}')
            if not chart: continue
            m, live = float(mark[1]), mark[3] == '边打边按'
            print('\n'.join(near(chart, round((m - before * (3 if live else 1)) * RES), round((m + after * (0.5 if live else 1)) * RES))) or '    nothing there')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('list', nargs='?'); ap.add_argument('--before', type=float, default=0.5); ap.add_argument('--after', type=float, default=0.5)
    a = ap.parse_args()
    main(Path(a.list).read_text(encoding='utf-8') if a.list else io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8').read(), a.before, a.after)
