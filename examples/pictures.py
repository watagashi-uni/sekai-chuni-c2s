"""Draws the README's pictures with chuni-chart-rs (README: where to put it).

  PYTHONPATH=tools python3 examples/pictures.py

docs/showcase.webp is a piece of a chart in docs/charts; docs/rules.webp is
demo.py's chart twice: PJSK's notes one for one, and what becomes of them.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image
from c2s import Chart, Long, Note, load_pjsk, save_c2s
from demo import demo
from draft import AIRS, path, span, trail
from settings import PICTURES, ROOT, local

BAR, FLOOR = 700, 2890        # pixels a measure, and where measure 0 is, in a picture of this length
COLUMNS = (26, 290), (272, 536)  # left and right of its two columns, measures 0-4 and 4-
BACK = (107, 114, 128)


def plain(p):
    """PJSK's chart with nothing converted: every note the c2s one that looks like it."""
    c = Chart(bpms=p.bpms, mets=p.mets, sfl=p.sfl)
    for n in p.notes: c.notes.append(Note('FLK' if n.trace else 'CHR' if n.crit else 'TAP', n.tick, *span(n.cell, n.width), air=AIRS.get(n.flick, '')))
    for l in p.longs:
        if l.kind == 'GUIDE': c.crushes += trail(l, color='GRN')
        else: c.longs.append(Long(l.kind, path(l), air=AIRS.get(l.flick, '')))
    return c.sort()


def strips(chart, folder):
    """Measures 1.4-3.1 and 4.3-6 of the chart drawn."""
    tool = ROOT / local().get('chuni_chart_rs', '.cache/chuni-chart-rs')
    subprocess.run([str(tool), 'render', str(chart), '-o', str(folder / 'out.png')], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    image = Image.open(folder / 'out.png').convert('RGB')
    y = lambda m: round(FLOOR - m * BAR)
    return [image.crop((COLUMNS[k][0], y(b - 4 * k), COLUMNS[k][1], y(a - 4 * k))) for k, a, b in ((0, 1.4, 3.1), (1, 4.3, 6))]


if __name__ == '__main__':
    with Image.open(PICTURES / '0624_append.webp') as whole:
        w, h = whole.size
        whole.convert('RGB').crop((round(w * .5222), round(h * .495), round(w * .822), round(h * .978))).save(ROOT / 'docs/showcase.webp', lossless=True, method=6)
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        (folder / 'demo.json').write_text(json.dumps(demo()))
        save_c2s(plain(load_pjsk(folder / 'demo.json')), folder / 'plain.c2s')
        subprocess.run([sys.executable, '-B', str(ROOT / 'examples/demo_song.py'), str(folder / 'demo.json'), str(folder / 'demo.c2s')], check=True)
        before, after = strips(folder / 'plain.c2s', folder), strips(folder / 'demo.c2s', folder)
    tiles = [before[0], after[0], before[1], after[1]]
    sheet = Image.new('RGB', (sum(t.width for t in tiles) + 60, tiles[0].height), BACK)
    x = 0
    for t, gap in zip(tiles, (0, 60, 0, 0)): sheet.paste(t, (x, 0)); x += t.width + gap
    sheet.save(ROOT / 'docs/rules.webp', lossless=True, method=6)
    for name in ('showcase', 'rules'): print(f'docs/{name}.webp', Image.open(ROOT / f'docs/{name}.webp').size)
