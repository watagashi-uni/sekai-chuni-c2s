"""A c2s chart beside the PJSK chart it is made from, and beside the game's own
chart of the song.

  compare.py append.json ours.c2s [official.c2s --offset 2] [--from 85 --to 110]

First every PJSK note nothing in ours is hit for: a key that went missing, or
one changed on purpose (say so in songs/<name>.py). And every AIR CRUSH plate
where PJSK has nothing at all: made up, so it goes. Then, with the official
chart, what each measure is made of in both. --offset: official measure minus
PJSK measure. Measures are PJSK's, from 0, which is also what ours count.
"""
import argparse
from collections import Counter
from c2s import RES, load_c2s, load_pjsk


def hit(c):
    """Every (tick, cell, width) of a c2s chart a hand has to be at."""
    out = [(n.tick, n.cell, n.width) for n in c.notes]
    out += [p[:3] for l in c.longs for p in l.points if p[3]]
    out += [p[:3] for l in c.lines for p in l.points if p[4]]
    return out + [(z.tick, z.cell, z.width) for z in c.crushes if z.interval]


def missing(p, c, slack=5):
    """[(tick, cell, width, what)] of PJSK notes with nothing of c on them.
    A trace along a long note is the hand that is there already."""
    at = {}
    for h in hit(c):
        for t in range(h[0] - slack, h[0] + slack + 1): at.setdefault(t, []).append(h)
    over = lambda a, w, b, v: min(a + w, b + v) - max(a, b) > 0.2
    covered = lambda t, a, w: any(over(h[1], h[2], a, w) for h in at.get(t, ()))
    held = lambda t, a, w: any(l.tick < t < l.last and over(*l.at(t), a, w) for l in c.longs)
    out = []
    for n in p.notes:
        if covered(n.tick, n.cell, n.width) or n.trace and held(n.tick, n.cell, n.width): continue
        out.append((n.tick, n.cell, n.width, ('critical ' if n.crit else '') + ('trace' if n.trace else 'tap') + (' flick' if n.flick else '')))
    for l in p.longs:
        q = l.points[0]
        if l.kind != 'GUIDE' and l.head and not covered(*q[:3]): out.append((*q[:3], 'head of a long note'))
    return sorted(out)


def made_up(p, c, slack=5):
    """The ticks of plates that stand for nothing in PJSK's chart: no note, and
    no long note that ends on a flick."""
    real = [n.tick for n in p.notes] + [l.last for l in p.longs if l.flick]
    return sorted({z.tick for z in c.crushes if z.interval and not any(abs(t - z.tick) <= slack for t in real)})


KINDS = ('TAP', 'CHR', 'FLK', 'HLD', 'SLD', 'AIR', 'line', 'plate', 'trail')


def bars(c, offset=0):
    """{measure: Counter of KINDS}."""
    out = {}
    def add(tick, kind): out.setdefault(tick // RES - offset, Counter())[kind] += 1
    for t, _, _, kind in c.heads(): add(t, kind)
    for n in c.notes:
        if n.air: add(n.tick, 'AIR')
    for l in c.longs:
        if l.air: add(l.last, 'AIR')
    for l in c.lines: add(l.points[0][0], 'line')
    for z in c.crushes: add(z.tick, 'plate' if z.interval else 'trail')
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('source'); ap.add_argument('ours'); ap.add_argument('official', nargs='?')
    ap.add_argument('--offset', type=int, default=0)
    ap.add_argument('--from', dest='first', type=int, default=0); ap.add_argument('--to', type=int, default=9999)
    a = ap.parse_args()
    ours = load_c2s(a.ours)
    inside = lambda m: a.first <= m < a.to
    gone = [m for m in missing(load_pjsk(a.source), ours) if inside(m[0] / RES)]
    print(len(gone), 'PJSK notes nothing is hit for')
    for t, cell, w, what in gone: print(f'  {t / RES:8.3f}  keys {cell:.0f}-{cell + w - 1:.0f}  {what}')
    extra = [t for t in made_up(load_pjsk(a.source), ours) if inside(t // RES)]
    if extra: print(f'{len(extra)} plates where PJSK has nothing: ' + ' '.join(f'{t / RES:.3f}' for t in extra))
    if a.official:
        mine, theirs = bars(ours), bars(load_c2s(a.official), a.offset)
        print('\nmeasure  ' + '  '.join(f'{k:>7}' for k in KINDS) + '   (ours/official)')
        for m in sorted(set(mine) | set(theirs)):
            if not inside(m): continue
            x, y = mine.get(m, Counter()), theirs.get(m, Counter())
            mark = ' '.join(w for w, odd in (('a line of ours alone', x['line'] and not y['line']), ('no line of ours', y['line'] and not x['line']),
                ('sparse', sum(y[k] for k in KINDS[:5]) > 1.5 * sum(x[k] for k in KINDS[:5]) + 2)) if odd)
            print(f'{m:7}  ' + '  '.join(f"{(str(x[k]) + '/' + str(y[k])) if x[k] or y[k] else '':>7}" for k in KINDS) + ('   ' + mark if mark else ''))
