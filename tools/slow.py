"""The slow parts of a chart: where it scrolls slowly while there is something to strike, and how hard that is.

  slow.py chart.c2s ...

Slow notes lie close together and creep, so that when to strike them is hard to see; some players do that easily and others never
do. Three things make it hard, and burden() is their product, added up over the chart:

  how slow      log2(UNDER / speed), at most MOST: at .475 times it is 1. Within 5% of the usual speed is not slow; what stands (under
                LEAST) is a stop for show. What was on the screen AHEAD of the stroke counts, not the moment alone.
  what to read  how many places to strike are on the screen at once that are new: CROWDED of them for each second at the usual speed
                are the full measure, half as many a quarter of it. What only goes on as it began is not new (unread()), so a trill of
                one hand or a jack is read once, fast as it may be; neither are long notes that lie there. A wide key is seen easily.
  what to play  what a stroke costs the hand, times the strain it is under by then (as in strain.levels, but only of what is struck in
                the slow part itself, not of what came before). Over a passage that is its strain squared times its length. And few
                notes are for show, or soon known by heart: a part of FEW rows counts half, one of less than FEWEST nothing.

The time is that of the chart: the scroll does not follow the tempo in this game, a file writes a slow part as a multiplier.

The mark (score()) is no share of other charts, unlike those of scores.py: of those of 12 and up only one in 50 has a slow part, and
most of these are easy. Players do differ in it, on the hardest of them more than in any technique elsewhere: who is good at one is
good at others. That is seen on those of 70 and more, not below.
"""
import argparse
import bisect
import math
import sys
from c2s import RES, load_c2s
from strain import BASE, FADE, SLOPE, WEIGHTS, costs

LEAST, UNDER = 0.1, 0.95    # times the usual speed: what is slow
GAP, SHORTEST = 1.0, 1.0    # seconds: slow parts nearer than this are one; what is slow for less than this in all is a jerk
AHEAD, MOST = 0.5, 2.0
FEWEST, FEW = 5, 10         # rows of a part
CROWDED, BESIDE = 12.0, 1.0   # new places a second, divided by the speed; counted this many seconds to either side
WIDE = 4                    # keys: a place of twice that is half as much to read
BACK, EVEN = 2, 2           # rows back that a row may be the same as; ticks that are the same beat
NEAR = 0.02                 # seconds: strokes this close to a row are of it
HALF = 0.3                  # burden() for its constant that is marked 50


def parts(chart):
    """{timeline: [[(from second, to second, speed), ...], ...]}: the slow parts of each, in pieces of one speed. 0 is what a key follows
    unless an SLA over it says otherwise."""
    lines = {}
    for t, d, v, line in [(*x, 0) for x in chart.sfl] + list(chart.slp):
        if LEAST <= v < UNDER and d > 0: lines.setdefault(line, []).append((chart.seconds(t), chart.seconds(t + d), v))
    out = {}
    for line, pieces in lines.items():
        joined, end = [], -math.inf
        for a, b, v in sorted(pieces):
            if a - end > GAP: joined.append([])
            joined[-1].append((a, b, v)); end = max(end, b)
        kept = [p for p in joined if sum(b - a for a, b, _ in p) >= SHORTEST - 1e-6]
        if kept: out[line] = kept
    return out


def timeline(chart, tick, cell, width):
    return next((line for t, c, w, d, line in chart.sla if t <= tick <= t + d and c < cell + width and cell < c + w), 0)


def slowness(pieces, s):
    """0 to MOST: how slow it was in the AHEAD seconds before s."""
    return sum(max(0.0, min(b, s) - max(a, s - AHEAD)) / AHEAD * min(MOST, math.log2(UNDER / v)) for a, b, v in pieces)


def unread(struck, i):
    """How many places there are to read in row i of `struck`, [(tick, .., .., slow part, its keys)]: keys that were there one row
    before, or two, on the same beat, are known. What lies side by side is one place."""
    tick, _, _, part, keys = struck[i]
    new = sorted(keys)
    for back in range(1, min(BACK, i) + 1):
        t, _, _, same, before = struck[i - back]
        if same != part: break
        if i > back and abs(tick - struck[i - 1][0] - (t - struck[i - back - 1][0])) > EVEN: continue
        new = min(new, sorted(keys - before), key=len)
    places = []
    for cell, width in new:
        if places and cell <= places[-1][1]: places[-1][1] = max(places[-1][1], cell + width)
        else: places.append([cell, cell + width])
    return sum(min(1.0, WIDE / (b - a)) for a, b in places)


def crowded(there, s, q):
    """0 to 1: how much there is to read on the screen around s, where it was q slow (slowness()); `there` is [(second, unread())] of
    the rows of the slow part."""
    a, b = (cut(there, s + d, key=lambda x: x[0]) for cut, d in ((bisect.bisect_left, -BESIDE), (bisect.bisect_right, BESIDE)))
    return min(1.0, sum(n for _, n in there[a:b]) / (2 * BESIDE) * 2 ** q / UNDER / CROWDED) ** 2


def rows(chart, perf):
    """[(tick, what the row adds to burden() squared, (timeline, number) of the slow part it is in)] of all rows struck in slow parts."""
    slow = parts(chart)
    if not slow: return []
    at = {}
    for t, cell, width, _ in chart.heads(): at.setdefault(t, set()).add((cell, width))
    struck = []   # (tick, second, how slow, part, keys), of all rows
    for t in sorted(at):
        s, most, total = chart.seconds(t), (0.0, None), 0.0
        for cell, width in at[t]:
            line = timeline(chart, t, cell, width)
            for k, pieces in enumerate(slow.get(line, ())):
                q = slowness(pieces, s)
                total += q; most = max(most, (q, (line, k)), key=lambda x: x[0])
        struck.append((t, s, total / len(at[t]), most[1], at[t]))
    when = {}
    for k, (_, s, _, part, _) in enumerate(struck): when.setdefault(part, []).append((s, unread(struck, k)))
    out, load, before, events, i = [], [0.0, 0.0], [0.0, 0.0], costs(chart, perf), 0
    for (t, s, q, part, _), after in zip(struck, [x[1] for x in struck[1:]] + [math.inf]):
        mine, few = part is not None and len(when[part]) >= FEWEST, len(when[part]) / (len(when[part]) + FEW)
        done, much = 0.0, crowded(when[part], s, q) if mine else 0.0
        while i < len(events) and events[i][0] < after - NEAR:   # the row's strokes, and what the long notes do up to the next
            u, side, c = events[i][:3]; i += 1
            if not mine: continue
            cost = much * sum(v * c[x] for x, v in WEIGHTS.items())
            load[side] = load[side] * math.exp((before[side] - u) / FADE) + cost; before[side] = u
            done += cost * load[side]
        if mine: out.append((t, q * done * few ** 2, part))
    return out


def burden(chart, perf): return math.sqrt(sum(x for _, x, _ in rows(chart, perf)))


def for_its(constant, raw):
    """burden() beside the strain that is usual at a constant."""
    return raw / math.exp((constant - BASE) / SLOPE)


def score(constant, raw):
    """0: nothing slow to play. Else 1 to 99: burden() adds up squares, and 50 is HALF of them."""
    x = for_its(constant, raw) ** 2
    return round(min(99.0, max(1.0, 100 * x / (x + HALF ** 2))), 1) if raw > 0 else 0.0


def places(chart, perf):
    """[{'from', 'to': ticks, 'slowest', 'fastest': times the usual speed, 'seconds': how long it is slow, 'keys', 'share': of the chart's
    burden, squared}] of the slow parts with something to strike, in time order; those of several timelines at once are one."""
    struck, slow = rows(chart, perf), parts(chart)
    whole = sum(x for _, x, _ in struck)
    if whole <= 0: return []
    found = {}
    for t, x, where in struck: found.setdefault(where, []).append((t, x))
    keys = [t for t, *_ in chart.heads()]
    out = []
    for (line, k), mine in sorted(found.items(), key=lambda x: x[1][0][0]):
        a, b, pieces = mine[0][0], mine[-1][0], slow[line][k]
        now = {'from': a, 'to': b, 'slowest': min(v for *_, v in pieces), 'fastest': max(v for *_, v in pieces),
            'seconds': sum(y - x for x, y, _ in pieces), 'share': sum(x for _, x in mine) / whole}
        if out and a <= out[-1]['to']:
            was = out[-1]
            now = {'from': was['from'], 'to': max(b, was['to']), 'slowest': min(now['slowest'], was['slowest']), 'fastest': max(now['fastest'], was['fastest']),
                'seconds': max(now['seconds'], was['seconds']), 'share': now['share'] + was['share']}
            out.pop()
        out.append(now)
    for p in out: p['keys'] = bisect.bisect_right(keys, p['to']) - bisect.bisect_left(keys, p['from'])
    return out


def times(place):
    """0.6 倍, or 0.6～0.95 倍 if it changes."""
    a, b = (f'{place[k]:.2f}'.rstrip('0').rstrip('.') for k in ('slowest', 'fastest'))
    return f'{a} 倍' if a == b else f'{a}～{b} 倍'


def main():
    from fingers import perform
    from rate import rate   # (which reads this file)
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0]); ap.add_argument('charts', nargs='+')
    for path in ap.parse_args().charts:
        chart = load_c2s(path); perf = perform(chart)
        print(f"{path}：慢速 {rate(chart, perf)['slow']['score']:.0f}")
        for p in places(chart, perf): print(f"  {p['from'] / RES:.2f}～{p['to'] / RES:.2f} 小节，{times(p)}，慢 {p['seconds']:.1f} 秒，{p['keys']} 键，占 {100 * p['share']:.0f}%")


if __name__ == '__main__': sys.exit(main())
