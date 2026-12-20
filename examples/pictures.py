"""Draws the README's pictures: pieces of charts, PJSK's beside what became of them.

  PYTHONPATH=tools python3 examples/pictures.py [name ...]

Left, PJSK's chart as the SUS renderer of Uni-PJSK-Viewer-Frontend draws it
(`viewer` in local.json: its checkout, with node_modules; original.mjs runs it);
right, charts/ as chuni-chart-rs does. Both to the same scale: a second is as
high, the field as wide. docs/showcase.webp, at the top, is cut from a temporary render.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image
from build import original
from c2s import RES, load_c2s
from settings import CHARTS, ROOT, local

OUT = ROOT / 'docs/examples'
# What is shown: file, chart, measures from and to (PJSK's, within four from a multiple of four).
PIECES = [
    ('air-hold', '0447_append', 64.9, 66.65),
    ('air-crush', '0120_append', 20.1, 21.9),
    ('one-hand', '0448_append', 49.05, 50.8),
    ('drawing', '0624_append', 55.95, 57.7),
    ('small-keys', '0447_append', 111.95, 113.05),
    ('heart', '0796_master', 33.9, 35.2),
]
# chuni-chart-rs, in pixels: one column's field, the labels beside it, and what is under its first measure.
LEFT, WIDTH, BEFORE, AFTER, FLOOR = 68, 160, 46, 50, 126
# The viewer's, likewise: 12 lanes of 16 between margins of 40, 32 above and below.
LANES, MARGIN, FOOT = 192, 40, 32


def piece(chart, first, last, folder):
    c = load_c2s(CHARTS / f'{chart}.c2s')
    column = int(first + .5) // 4
    second = lambda m: c.seconds(round(m * RES)) - c.seconds(column * 4 * RES)
    tool = ROOT / local().get('chuni_chart_rs', '.cache/chuni-chart-rs')
    said = subprocess.run([str(tool), 'render', str(CHARTS / f'{chart}.c2s'), '--column', str(column + 1), '-o', str(folder / 'ours.png')], check=True, capture_output=True, text=True)
    pace = float(re.search(r'([\d.]+) px/s', said.stdout + said.stderr)[1])
    ours = Image.open(folder / 'ours.png').convert('RGB')
    floor = ours.height - FLOOR
    ours = ours.crop((LEFT - BEFORE, round(floor - second(last) * pace), LEFT + WIDTH + AFTER, round(floor - second(first) * pace)))
    scale = WIDTH / LANES
    subprocess.run(['node', str(ROOT / 'examples/original.mjs'), str(ROOT / local()['viewer']), str(original(chart)), str(folder / 'theirs.png'), str(column), str(pace / scale), str(scale)], check=True, stdout=subprocess.DEVNULL)
    theirs = Image.open(folder / 'theirs.png').convert('RGB')
    foot = theirs.height - FOOT * scale
    paper = Image.new('RGB', (round((MARGIN + LANES + 6) * scale), ours.height), theirs.getpixel((1, 1)))   # it may begin below the column
    paper.paste(theirs, (0, round(second(last) * pace - foot)))
    both = Image.new('RGBA', (paper.width + 28 + ours.width, ours.height))
    both.paste(paper, (0, 0)); both.paste(ours, (paper.width + 28, 0))
    return both


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        if not sys.argv[1:] or 'showcase' in sys.argv[1:]:
            tool = ROOT / local().get('chuni_chart_rs', '.cache/chuni-chart-rs')
            png = Path(folder) / 'showcase.png'
            subprocess.run([str(tool), 'render', str(CHARTS / '0624_append.c2s'), '-o', str(png)], check=True)
            with Image.open(png) as whole:
                w, h = whole.size
                whole.convert('RGB').crop((round(w * .5222), round(h * .495), round(w * .822), round(h * .978))).save(
                    ROOT / 'docs/showcase.webp', lossless=True, method=6)
        for name, chart, first, last in PIECES:
            if sys.argv[1:] and name not in sys.argv[1:]: continue
            image = piece(chart, first, last, Path(folder))
            image.save(OUT / f'{name}.webp', lossless=True, method=6)
            print(f'docs/examples/{name}.webp', image.size)
