"""The slow parts of a chart: where it scrolls slowly while there is something to strike, and how hard that is.

  slow.py chart.c2s ...

Slow notes lie close together and creep, so that when to strike them is hard to see; some players do that easily and others never
do. Two things make it hard, and burden() is their product, added up over the chart:

  how slow    log2(UNDER / speed), at most MOST: at .475 times it is 1. Within 5% of the usual speed is not slow; what stands (under
              LEAST) is a stop for show. What was on the screen AHEAD of the stroke counts, not the moment alone.
  what to play  what a stroke costs the hand, times the strain it is under by then (as in strain.levels, but only of what is struck in
              the slow part itself, not of what came before). Over a passage that is its strain squared times its length. And few notes
              are for show, or soon known by heart: a part of FEW rows counts half, one of less than FEWEST nothing; and where they
              lie further apart on the screen than CROWDED rows a second do at the usual speed, a stroke costs less. (Striking over a
              long note costs the same at any pace, so without that a tap now and then over one that fills the lane was the hardest of
              all.)

The time is that of the chart: the scroll does not follow the tempo in this game, a file writes a slow part as a multiplier.

The mark (score()) is beside other slow charts, unlike those of scores.py: 50 is harder in its slow parts than half of the official
charts of 12 and up that have any, for their constant. Only one such chart in 50 has. Players do differ in it, on the hardest of them
more than in any technique elsewhere: who is good at one is good at others. Below the middle nothing of that is seen.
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
CROWDED, BESIDE = 8.0, 1.0  # rows a second, divided by the speed; counted this many seconds to either side
NEAR = 0.02                 # seconds: strokes this close to a row are of it
SHARES = [k / 20 for k in range(21)]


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


def crowded(times, s, q):
    """0 to 1: how close the rows at `times`, all of one slow part, lie on the screen around s, where it was q slow (slowness())."""
    near = (bisect.bisect_right(times, s + BESIDE) - bisect.bisect_left(times, s - BESIDE)) / (2 * BESIDE)
    return min(1.0, near * 2 ** q / UNDER / CROWDED) ** 2


def rows(chart, perf):
    """[(tick, what the row adds to burden() squared, (timeline, number) of the slow part it is in)] of all rows struck in slow parts."""
    slow = parts(chart)
    if not slow: return []
    at = {}
    for t, cell, width, _ in chart.heads(): at.setdefault(t, set()).add((cell, width))
    struck = []   # (tick, second, how slow, part), of all rows
    for t in sorted(at):
        s, most, total = chart.seconds(t), (0.0, None), 0.0
        for cell, width in at[t]:
            line = timeline(chart, t, cell, width)
            for k, pieces in enumerate(slow.get(line, ())):
                q = slowness(pieces, s)
                total += q; most = max(most, (q, (line, k)), key=lambda x: x[0])
        struck.append((t, s, total / len(at[t]), most[1]))
    when = {}
    for _, s, _, part in struck: when.setdefault(part, []).append(s)
    out, load, before, events, i = [], [0.0, 0.0], [0.0, 0.0], costs(chart, perf), 0
    for (t, s, q, part), after in zip(struck, [x[1] for x in struck[1:]] + [math.inf]):
        mine, few = part is not None and len(when[part]) >= FEWEST, len(when[part]) / (len(when[part]) + FEW)
        done, close = 0.0, crowded(when[part], s, q) if mine else 0.0
        while i < len(events) and events[i][0] < after - NEAR:   # the row's strokes, and what the long notes do up to the next
            u, side, c = events[i][:3]; i += 1
            if not mine: continue
            cost = close * sum(v * c[k] for k, v in WEIGHTS.items())
            load[side] = load[side] * math.exp((before[side] - u) / FADE) + cost; before[side] = u
            done += cost * load[side]
        if mine: out.append((t, q * done * few ** 2, part))
    return out


def burden(chart, perf): return math.sqrt(sum(x for _, x, _ in rows(chart, perf)))


def for_its(constant, raw):
    """burden() beside the strain that is usual at a constant."""
    return raw / math.exp((constant - BASE) / SLOPE)


def fit(charts):
    """The table score() reads, of [(constant, burden())]: quantiles of those that have any."""
    xs = sorted(for_its(c, raw) for c, raw in charts if raw > 0)
    def at(share):
        k = share * (len(xs) - 1)
        i = min(int(k), len(xs) - 2)
        return xs[i] + (xs[i + 1] - xs[i]) * (k - i)
    return {'marks': [float(f'{at(p):.4g}') for p in SHARES] if len(xs) > 1 else [0.0] * len(SHARES)}


def score(constant, raw, table):
    """0: nothing slow to play. Else 1 to 99, how many in a hundred of the slow charts are less hard in it."""
    if raw <= 0: return 0.0
    x, marks = for_its(constant, raw), table['marks']
    i = bisect.bisect_right(marks, x)
    if i in (0, len(marks)): return 99.0 if i else 1.0
    share = SHARES[i - 1] + (SHARES[i] - SHARES[i - 1]) * (x - marks[i - 1]) / (marks[i] - marks[i - 1])
    return round(min(99.0, max(1.0, 100 * share)), 1)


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
