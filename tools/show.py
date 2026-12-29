"""A chart's records in words, a line a tick.

  show.py chart --from 49 --to 51 [--offset 0]

A chart is a .c2s, or the .json sus_to_json makes of a PJSK .sus. Each line:
the measure (counted from 0), the seconds since the line before, what is struck
there with the keys it covers (0-4 is the first four), and what is held then.
PJSK's: ! critical, t a trace, U L R a flick. Ours: the record's name, its AIR.
"""
import argparse
from c2s import RES, load_c2s, load_pjsk


def rows(c, first, last, offset=0):
    """[(tick, [what is struck], [what is held])]."""
    g = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    keys = lambda a, w: f'{g(a)}-{g(a + w)}'
    inside = lambda t: first <= t / RES - offset < last
    out = {}
    def add(t, text): out.setdefault(t, []).append(text)
    for n in c.notes:
        if inside(n.tick): add(n.tick, ('t' if getattr(n, 'trace', 0) else '') + ('!' if getattr(n, 'crit', 0) else '') + (n.kind if getattr(n, 'kind', '') else '') + keys(n.cell, n.width) + (n.flick or '') + (getattr(n, 'air', '') or ''))
    for l in c.longs:
        end = f'{l.last / RES - offset:.3f}'
        if inside(l.tick): add(l.tick, f"[{l.kind}{'!' if l.ex else ''} {keys(*l.points[0][1:3])} to {end}]")
        if inside(l.last): add(l.last, f"({keys(*l.points[-1][1:3])} ends{' ' + (getattr(l, 'flick', '') or getattr(l, 'air', '') or '')})".replace(' )', ')'))
    for l in getattr(c, 'lines', ()):
        if inside(l.points[0][0]): add(l.points[0][0], f"<AIR line {keys(*l.points[0][1:3])} to {l.points[-1][0] / RES - offset:.3f}>")
        for t, x, w, _, action in l.points:
            if action and inside(t): add(t, f'ACTION {keys(x, w)}')
    for z in getattr(c, 'crushes', ()):
        if not z.interval and inside(z.tick): add(z.tick, f'trail {keys(z.cell, z.width)} {z.color}')
        for t, x, w, _ in z.plates():
            if inside(t): add(t, f'plate {keys(x, w)} {z.color}')
    return [(t, sorted(out[t]), sorted(keys(*l.at(t)) for l in c.longs if l.tick < t < l.last and l.kind != 'GUIDE')) for t in sorted(out)]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('chart'); ap.add_argument('--from', dest='first', type=float, default=0); ap.add_argument('--to', type=float, default=1e9); ap.add_argument('--offset', type=float, default=0)
    a = ap.parse_args()
    c = load_c2s(a.chart) if a.chart.endswith('.c2s') else load_pjsk(a.chart)
    before = None
    for t, struck, held in rows(c, a.first, a.to, a.offset):
        print(f"{t / RES - a.offset:9.4f} +{c.seconds(t) - c.seconds(before) if before is not None else 0:.3f}  {' '.join(struck)}" + (f"   | held {' '.join(held)}" if held else '')); before = t
