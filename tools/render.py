"""Draws charts side by side, time upwards, to compare them.

  render.py out.png [--from M] [--to M] [--rows 4] chart[:offset] ...

A chart is a .c2s, or the .json sus_to_json makes of a PJSK .sus; `offset`
measures are added to it. Colours: TAP red, ExTAP yellow, FLICK cyan, HOLD
orange, SLIDE blue, AIR green (up) / magenta (down), AIR HOLD and AIR SLIDE
lines green, AIR CRUSH violet; PJSK traces thin, flicks with an arrow, guides
pale green.
"""
import argparse
from PIL import Image, ImageDraw
from c2s import RES, load_c2s, load_pjsk

ap = argparse.ArgumentParser()
ap.add_argument('out')
ap.add_argument('charts', nargs='+')
ap.add_argument('--from', dest='start', type=float, default=0)
ap.add_argument('--to', type=float, default=1e9)
ap.add_argument('--rows', type=int, default=4, help='measures a column')
ap.add_argument('--px', type=int, default=200, help='pixels a measure')
ap.add_argument('--cell', type=float, default=9)
a = ap.parse_args()
C = []
for name in a.charts:
    path, _, off = name.partition(':')
    C.append(((load_c2s if path.endswith('.c2s') else load_pjsk)(path), round(float(off or 0) * RES)))
end = max(max([n.tick + o for n in c.notes] + [l.last + o for l in c.longs] + [0]) for c, o in C) / RES + 1
start, stop = int(a.start), int(min(a.to, end) + .999)
cols = -(-(stop - start) // a.rows)
W, H = round(16 * a.cell), a.rows * a.px
gap, pad, left = 6, 22, 26
img = Image.new('RGB', (cols * (len(C) * (W + gap) + left), H + pad * 2), (14, 14, 18))
over = Image.new('RGBA', img.size)
for i, (c, off) in enumerate(C):
    for col in range(cols):
        m0 = start + col * a.rows
        x0 = col * (len(C) * (W + gap) + left) + left + i * (W + gap)
        tile = Image.new('RGBA', (W, H + pad * 2), (24, 24, 30, 255))
        g = ImageDraw.Draw(tile)
        Y = lambda t: pad + H - (t + off - m0 * RES) * a.px / RES
        X = lambda cell: cell * a.cell
        for q in range(a.rows * 4 + 1):
            g.line((0, pad + H - q * a.px / 4, W, pad + H - q * a.px / 4), (95, 95, 105, 255) if q % 4 == 0 else (45, 45, 52, 255))
        for q in range(1, 4): g.line((X(q * 4), 0, X(q * 4), H + pad * 2), (45, 45, 52, 255))
        layer = Image.new('RGBA', tile.size); gl = ImageDraw.Draw(layer)
        lo, hi = (m0 - .5) * RES - off, (m0 + a.rows + .5) * RES - off
        for l in c.longs:
            if l.last < lo or l.tick > hi: continue
            col3 = {'HLD': (255, 150, 40, 120), 'SLD': (60, 130, 255, 120), 'GUIDE': (130, 230, 130, 60)}[l.kind]
            for j in range(1, len(l.points)):
                t0, t1 = l.points[j - 1][0], l.points[j][0]
                n = 8 if l.ease and l.ease[j - 1] else 1
                P = []
                for k in range(n + 1):
                    t = t0 + (t1 - t0) * k / n
                    if t1 == t0: cw = l.points[j][1:3]
                    elif k == 0: cw = l.points[j - 1][1:3]
                    elif k == n: cw = l.points[j][1:3]
                    else: cw = l.at(t)
                    P.append((t, *cw))
                gl.polygon([(X(p[1]), Y(p[0])) for p in P] + [(X(p[1] + p[2]), Y(p[0])) for p in reversed(P)], col3)
        tile.alpha_composite(layer)
        layer = Image.new('RGBA', tile.size); gl = ImageDraw.Draw(layer)
        for z in c.crushes:
            if z.tick + z.duration < lo or z.tick > hi: continue
            for k in ([] if not z.interval else [0] if z.interval >= 38400 else range(0, z.duration + 1, z.interval)):
                f = k / z.duration if z.duration else 0
                cc, ww = z.cell + (z.cell2 - z.cell) * f, z.width + (z.width2 - z.width) * f
                gl.rectangle((X(cc) + 1, Y(z.tick + k) - 2, X(cc + ww) - 1, Y(z.tick + k) + 2), (200, 90, 255, 255))
            if z.color == 'NON': continue
            # A thin line in the middle of its keys, however many.
            gl.line((X(z.cell + z.width / 2), Y(z.tick), X(z.cell2 + z.width2 / 2), Y(z.tick + z.duration)),
                    (0, 0, 0, 255) if z.color == 'BLK' else (190, 90, 255, 230), max(2, round(a.cell * (0.5 if z.color == 'DEF' else 0.25))))
        for l in c.lines:
            if l.points[-1][0] < lo or l.points[0][0] > hi: continue
            for p, q in zip(l.points, l.points[1:]):
                gl.line((X(p[1] + p[2] / 2), Y(p[0]), X(q[1] + q[2] / 2), Y(q[0])), (90, 255, 60, 255), 2)
                if q[4]: gl.rectangle((X(q[1]) + 2, Y(q[0]) - 2, X(q[1] + q[2]) - 2, Y(q[0]) + 1), (255, 120, 220, 255))
        tile.alpha_composite(layer)
        g = ImageDraw.Draw(tile)
        def bar(t, cell, w, color, h=3):
            g.rectangle((X(cell) + 1, Y(t) - h, X(cell + w) - 1, Y(t) + h), color)
        def arrow(t, cell, w, color, d, down=False):
            x, y, s = X(cell + w / 2), Y(t) - 5, 4
            dx = {'L': -6, 'R': 6}.get(d, 0)
            if down: g.polygon([(x - s, y - 8), (x + s, y - 8), (x + dx, y)], color)
            else: g.polygon([(x - s, y), (x + s, y), (x + dx, y - 8)], color)
        airs = {'AIR': 'U', 'AUL': 'L', 'AUR': 'R', 'ADW': 'U', 'ADL': 'L', 'ADR': 'R'}
        green, magenta = (70, 255, 70, 255), (255, 80, 255, 255)
        for l in c.longs:
            if l.last < lo or l.tick > hi or l.kind == 'GUIDE': continue
            base = (255, 150, 40, 255) if l.kind == 'HLD' else (70, 140, 255, 255)
            for t, cell, w, shown in l.points[1:]:
                if shown: bar(t, cell, w, (150, 190, 255, 255) if l.kind == 'SLD' else (255, 200, 130, 255), 1)
            if l.head: bar(l.tick, *l.points[0][1:3], (255, 225, 60, 255) if l.ex else base)
            if l.air: arrow(l.last, *l.points[-1][1:3], magenta if l.air[1] == 'D' else green, airs[l.air], l.air[1] == 'D')
            if l.flick: arrow(l.last, *l.points[-1][1:3], (255, 130, 190, 255), l.flick)
        for n in c.notes:
            if not lo <= n.tick <= hi: continue
            if n.trace: bar(n.tick, n.cell, n.width, (255, 220, 60, 255) if n.crit else (100, 230, 150, 255), 1)
            elif n.kind != 'AIR': bar(n.tick, n.cell, n.width, {'TAP': (255, 225, 60, 255) if n.crit else (235, 60, 70, 255), 'CHR': (255, 225, 60, 255), 'FLK': (60, 220, 255, 255)}[n.kind])
            if n.air: arrow(n.tick, n.cell, n.width, magenta if n.air[1] == 'D' else green, airs[n.air], n.air[1] == 'D')
            elif n.flick and n.kind != 'FLK': arrow(n.tick, n.cell, n.width, (255, 130, 190, 255), n.flick)
        img.paste(tile.convert('RGB'), (x0, 0))
        if i == 0:
            d = ImageDraw.Draw(img)
            for q in range(a.rows): d.text((x0 - 24, pad + H - q * a.px - 12), str(m0 + q), (255, 255, 255))
img.save(a.out)
print(a.out, img.size, f'measures {start}-{stop}')
