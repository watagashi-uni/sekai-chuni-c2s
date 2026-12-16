"""What charts are made of: counts over a folder of c2s, or one chart beside them.

  stats.py DIR [--kind 03,04] [--chart ours.c2s ...]
  stats.py DIR --gestures [--kind 03,04]

The numbers in docs/charting.md come from this. The charts counted are not
part of this repository. With --chart each line also shows where that chart
stands among them (its percentile): far out means look again, not wrong.
"""
import argparse
from bisect import bisect_left
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
from c2s import RES, load_c2s
from check import HOLD_ON_SLIDE, RAPID_LIFT, STAIR_ON_SLIDE, doubled, rapid_lifts


def over(a, w, b, v): return min(a + w, b + v) - max(a, b) > 0


def measure(path):
    """({name: number}, {name: Counter}) of one chart."""
    c = load_c2s(path)
    heads = c.heads()
    if len(heads) < 50: return None
    sec = c.seconds
    last = max([h[0] for h in heads] + [l.last for l in c.longs])
    minutes = max(0.2, (sec(last) - sec(heads[0][0])) / 60)
    n, k = {}, {}
    total = len(heads)
    kinds = Counter(h[3] for h in heads)
    flk = sorted((x for x in c.notes if x.kind == 'FLK'), key=lambda x: x.tick)
    airs = [(x.tick, x.cell, x.width, x.air) for x in c.notes if x.air] + [(l.last, *l.points[-1][1:3], l.air) for l in c.longs if l.air]
    n['heads a minute'] = total / minutes
    for name in ('TAP', 'CHR', 'FLK', 'HLD', 'SLD'): n[f'{name} share'] = kinds[name] / total
    n['AIR share'] = len(airs) / total
    n['AIR lines a minute'] = len(c.lines) / minutes
    plates = [z for z in c.crushes if z.interval]
    trails = [z for z in c.crushes if not z.interval]
    n['crush pieces a minute'] = len(plates) / minutes
    n['trail pieces a minute'] = len(trails) / minutes
    n['narrow (1-2 keys) share'] = sum(h[2] <= 2 for h in heads) / total
    n['wide (8+ keys) share'] = sum(h[2] >= 8 for h in heads) / total
    # Trails: what a chart draws without judging it.
    k['trail colour'] = Counter(z.color for z in trails)
    k['trail height'] = Counter('floor' if max(z.height, z.height2) <= 1.01 else 'rising' if abs(z.height - z.height2) > 0.4 else 'low' if z.height < 4 else 'line height' for z in trails)
    k['trail width'] = Counter(str(z.width) if z.width < 4 else '4-7' if z.width < 8 else '8+' for z in trails)
    def beside(z):
        mid, t = z.tick + z.duration / 2, z.tick + z.duration
        if any(l.tick <= mid <= l.last and over(*l.at(mid), (z.cell + z.cell2) / 2, (z.width + z.width2) / 2) for l in c.longs): return 'over a long note'
        if any(l.points[0][0] <= mid <= l.points[-1][0] for l in c.lines): return 'while a line goes'
        near = sum(z.tick - 12 <= h[0] <= t + 12 for h in heads)
        return 'nothing else to play' if near <= 2 else 'among notes'
    k['trail place'] = Counter(beside(z) for z in trails)
    # AIR lines: how long, and what the other hand does meanwhile.
    k['line seconds'], k['line under'], k['line lands'] = Counter(), Counter(), Counter()
    for l in c.lines:
        a, b = l.points[0][0], l.points[-1][0]
        s = sec(b) - sec(a)
        k['line seconds']['<0.25' if s < .25 else '<0.5' if s < .5 else '<1' if s < 1 else '<2' if s < 2 else '2+'] += 1
        under = [h for h in heads if a < h[0] < b]
        gaps = [sec(q[0]) - sec(p[0]) for p, q in zip(under, under[1:]) if q[0] > p[0]]
        fast = [(p, q) for p, q in zip(under, under[1:]) if 0 < sec(q[0]) - sec(p[0]) < 0.085]
        k['line under']['nothing' if not under else 'FLK runs' if fast and all('FLK' in (p[3], q[3]) for p, q in fast) else 'TAPs closer than 0.085 s' if fast else 'notes a hand can take' if gaps or under else ''] += 1
        land = [h for h in heads if abs(h[0] - b) <= 2 and over(h[1], h[2], *l.points[-1][1:3])]
        k['line lands'][land[0][3] if land else 'in the air'] += 1
    # Flicks: in runs, how far apart, and after what.
    k['FLK run'], k['FLK after'] = Counter(), Counter()
    run = []
    for x in flk + [None]:
        if run and (x is None or sec(x.tick) - sec(run[-1].tick) > 0.12):
            k['FLK run'][str(len(run)) if len(run) < 6 else '6+'] += 1
            t = run[0].tick
            if any(abs(l.last - t) <= 2 for l in c.longs): k['FLK after']['the end of a long note, same moment'] += 1
            elif any(0 < sec(t) - sec(h[0]) < 0.12 for h in heads if h[3] != 'FLK'): k['FLK after']['a note just before'] += 1
            else: k['FLK after']['nothing'] += 1
            run = []
        if x: run.append(x)
    # Slides: they have a head and an end, always.
    slides = [l for l in c.longs if l.kind == 'SLD']
    k['slide seconds'], k['slide nodes'] = Counter(), Counter()
    for l in slides:
        s = sec(l.last) - sec(l.tick)
        k['slide seconds']['<0.1' if s < .1 else '<0.2' if s < .2 else '<0.5' if s < .5 else '<1' if s < 1 else '1+'] += 1
        shown = sum(q[3] for q in l.points) - 2
        k['slide nodes'][str(shown) if shown < 4 else '4+'] += 1
    n['slides at once, most'] = max((sum(m.tick <= l.tick < m.last for m in c.longs) for l in slides), default=0)
    return n, k


def gestures(path):
    """Keep short charts in the denominator and surface any parse error."""
    c = load_c2s(path)
    counts = Counter(what for _, what in doubled(c))
    # Compare with ordinary shared heads. Count each span once, and only
    # exact pairs so that a larger fan of slides does not inflate the count.
    pairs = {}
    for t, x, w, kind in c.heads():
        pairs.setdefault((t, x, w), []).append(kind)
    for kinds in pairs.values():
        if len(kinds) == 2 and 'SLD' in kinds and ('CHR' in kinds or kinds.count('SLD') == 2):
            counts['same keys at the same tick: ' + '+'.join(sorted(kinds))] += 1
    counts.update(RAPID_LIFT for _ in rapid_lifts(c))
    return counts


def gesture_counts(files):
    charts, places = Counter(), Counter()
    with Pool(min(8, len(files) or 1)) as pool:
        for counts in pool.imap_unordered(gestures, files, 8):
            charts.update(counts.keys())
            places.update(counts)
    print(len(files), 'charts')
    for what in sorted(set(places) | {HOLD_ON_SLIDE, RAPID_LIFT, STAIR_ON_SLIDE}):
        print(f'{what}: charts {charts[what]}, places {places[what]}')


def safe(path):
    try: return measure(path)
    except Exception: return None


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder'); ap.add_argument('--kind', default='03,04'); ap.add_argument('--chart', nargs='*', default=[])
    ap.add_argument('--gestures', action='store_true', help='count rare combinations in the folder, including short charts')
    a = ap.parse_args()
    files = [str(f) for k in a.kind.split(',') for f in sorted(Path(a.folder).rglob(f'*_{k}.c2s'))]
    if a.gestures:
        gesture_counts(files)
        raise SystemExit
    with Pool() as pool: found = [r for r in pool.imap_unordered(safe, files, 8) if r]
    ours = [(Path(f).stem, measure(f)) for f in a.chart]
    print(len(found), 'charts')
    for name in found[0][0]:
        v = sorted(r[0][name] for r in found)
        q = lambda p: v[min(len(v) - 1, int(p * len(v)))]
        print(f'{name:26} 10% {q(.1):7.2f}  50% {q(.5):7.2f}  90% {q(.9):7.2f}  99% {q(.99):7.2f}', *(f'| {s} {m[0][name]:.2f} ({bisect_left(v, m[0][name]) * 100 // len(v)}%)' for s, m in ours))
    for name in found[0][1]:
        c = sum((r[1][name] for r in found), Counter()); t = sum(c.values()) or 1
        print(f'{name:26}', f'{sum(bool(r[1][name]) for r in found)} charts;', ', '.join(f'{x} {v * 100 / t:.0f}%' for x, v in c.most_common(9)))
        for s, m in ours: print(' ' * 26, s + ':', ', '.join(f'{x} {v}' for x, v in m[1][name].most_common(9)))
