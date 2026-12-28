"""Says how hard a c2s is from moment to moment, for each hand, and sums it up in numbers.

  strain.py chart.c2s ...        the level of the whole, and its hardest places
  strain.py --numbers chart.c2s  what features() gives

fingers.py says how a chart is played. Here every stroke of a hand gets costs (CURVES):
how soon it follows the last one, whether that was the same key or another, what is held
meanwhile, how near the next wrong key is, and so on. Costs run together into strain,
which fades within a second or two. features() sums that up, with some counts of the
whole chart, for a regression on the constant (定数); curve() is the same over time, to draw.

Why it is as it is, from official charts of 12 and up: averages say more about the constant
than peaks do, whether rubbed and swept notes count in full or not; what kind of stroke it
is matters more than how it is added up, or how fast it fades; which hand strikes matters
much, and which finger next to nothing more, so no number hangs on that. Nor does one on the
scroll or on changes of tempo: they were tried, those c2s.py does not read too, and said nothing.
"""
import argparse
import bisect
import math
from collections import Counter
from c2s import RES, load_c2s
from fingers import perform
from patterns import View, alone

UP = ('AIR', 'AUL', 'AUR')
FRAME = 1 / 60
CHORD = 0.008      # seconds: what one hand strikes within this is one stroke
FAST = 0.07        # seconds: a hand strikes no sooner again than this (closer than 4 frames one press takes both: 餡蜜), so it gets no harder either
SLOW = 0.4         # and from here on there is time enough
SOFT = 0.35        # what a stroke counts for that is rubbed or swept along
SHARE = 0.5        # of the keys in common: the same place
NARROW, WIDE = 2.5, 8   # keys: what is swept over, and what both hands can rub at once
REACH = 1          # keys left out between two notes that one motion still takes
# Rubbed or swept in full when the notes follow each other within the first of these seconds, not at all from the second on.
FLICKS, FLICKED = (0.10, 0.25), (0.08, 0.18)   # flicks on one place, and to one side
RUBBED, SWEPT = (0.05, 0.075), (0.05, 0.07)    # others: WIDE ones on one place, and those of NARROW keys to one side
APART = max(FLICKS + FLICKED)

CURVES = {   # a stroke's costs; "fast" is pace(): 0 from 0.4 s, 1 at 0.2 s, 3 at 0.1 s since the hand's last stroke
    'press': 'a stroke', 'notes': 'its notes', 'jack': 'fast, on the same key', 'hammer': 'the same squared: a few fast ones weigh more than many slow ones', 'alt': 'fast, on another key', 'trill': 'fast, back on the key before last', 'exact': 'fast, no ExTAP',
    'twice': 'fast, out of step with the stroke before', 'small': 'a narrow key',
    'land': 'soon after this hand went up', 'lift': 'the hand goes up', 'flickair': 'a flick that goes up', 'start': 'a long note begins',
    'hold': 'long notes this hand holds', 'over': 'struck on top of a long note', 'under': 'below an AIR line', 'change': 'another kind of note than before',
    'unison': 'both hands at once', 'mixed': 'both at once, but not the same kind', 'pair': 'fast, both at once',
    'splash': 'fast, and a wrong key near that would be judged (巻き込み)', 'close': 'no room beside the key', 'closing': 'fast, and no room',
    'steady': 'the hands in turn at an even speed', 'uneven': 'fast for both hands together, but not in turn', 'shift': 'fast, keys that overlap the last ones in part',
    'column': 'fast, the same keys whichever hand', 'broad': 'the same with keys of 8 and wider', 'gallop': 'a gap much shorter or longer than the last', 'novel': 'a pattern not seen before in the chart, nor its mirror image', 'odd': 'off the 1/16 and 1/24 grid',
    'run': 'rubbing or sweeping begins', 'turn': 'a long note turns back'}

# The level of a moment: what the two hands go through, as the constant a chart would have that went on like it. Fitted on official charts of 12 and up.
WEIGHTS = {'land': 0.845, 'close': 0.509, 'over': 0.262, 'odd': 0.23, 'start': 0.142, 'hold': 0.122, 'under': 0.106, 'small': 0.0637, 'trill': 0.0582, 'shift': 0.044,
    'column': 0.0411, 'twice': 0.0398, 'exact': 0.0314, 'splash': 0.0249, 'steady': 0.0169}
BASE, SLOPE, POWER = 13.000, 1.697, 1.49
FADE, SHORT = 2.0, 0.5   # seconds: strain for the level, and for the peaks of single curves


def pace(d):
    """How hard it is to strike again after d seconds."""
    return 0.0 if d >= SLOW else 0.056 / (max(d, FAST) * (max(d, FAST) + 0.08))


def fade(x, a, b):
    """1 up to a, 0 from b on."""
    return min(1.0, max(0.0, (b - x) / (b - a)))


def gestures(xs):
    """xs: [(s, a, b, kind)] in time order. For each what it is part of and how much, 0 to 1: 'rub' (flicks or wide keys in a row on
    one place: 搓), 'sweep' (narrow ones in a row to one side: 米粒大划) or ''. The slower the less, so that no speed is a cliff."""
    out = [('', 0.0)] * len(xs)
    going, runs = [], []   # [indices, how much each, what, which way]
    for i, (s, a, b, kind) in enumerate(xs):
        best = None
        going = [r for r in going if s - xs[r[0][-1]][0] <= APART]
        for r in going:
            u, p, q, last = xs[r[0][-1]]
            d, wide, over, flicks = s - u, max(b - a, q - p), min(b, q) - max(a, p), kind == last == 'FLK'
            if d < 0.004: continue
            if over >= SHARE * wide and (flicks or min(b - a, q - p) >= WIDE): how, within = ['rub', 0], FLICKS if flicks else RUBBED
            elif over >= -1 and wide <= 5 and (flicks or b - a + q - p <= 2 * NARROW) and abs(a + b - p - q) >= 1:
                how, within = ['sweep', 1 if a + b > p + q else -1], FLICKED if flicks else SWEPT
            else: continue
            near = (d, abs(a + b - p - q))
            if d < within[1] and (not r[2] or how == r[2:]) and (best is None or near < best[0]): best = near, r, how, fade(d, *within)
        if best: r = best[1]; r[0].append(i); r[1].append(best[3]); r[2:] = best[2]
        else: going.append([[i], [0.0], '', 0]); runs.append(going[-1])
    for ix, much, what, _ in runs:
        if len(ix) >= (3 if what == 'sweep' and xs[ix[0]][3] == 'FLK' else 4):
            for i, x in zip(ix, much): out[i] = what, x
    return out


def risks(xs, how):
    """xs: [(s, a, b, takes any touch?)] in time order. For each (splash, close): how likely a hand there touches a key beside it that is
    due so soon that it counts, too early (巻き込み); and how much room is missing, of 8 keys."""
    # A touch counts for a note from 5 frames before it; where a note lies on some of its keys before it, from half the time
    # between them, 2 frames at least (判定保护). Within 2 frames it is JUSTICE CRITICAL all the same.
    early, lo = [5 * FRAME] * len(xs), 0
    for j, (s, a, b, _) in enumerate(xs):
        while s - xs[lo][0] > 10 * FRAME: lo += 1
        for u, p, q, _ in xs[lo:j]:
            if s - u > 0.002 and min(b, q) > max(a, p): early[j] = min(early[j], max(2 * FRAME, (s - u) / 2))
    out = []
    for i, (s, a, b, _) in enumerate(xs):
        left = right = 4.0
        splash = 0.0
        for j in range(i + 1, len(xs)):
            u, p, q, ex = xs[j]
            d, late = u - s, early[j] + 0.025   # (a hand is not that exact)
            if d > 0.11: break
            gap = max(p - b, a - q)
            if d <= 2 * FRAME or d >= late or gap < 0 or ex: continue
            struck = 1 - how[j][1] if how[i][0] == how[j][0] else 1.0   # (one motion takes both)
            splash += struck * max(0.0, 1 - gap / 3) * min(1.0, (d - 2 * FRAME) / 0.016, (late - d) / 0.025)
            room = 4 - struck * max(0.0, 4 - gap)
            if p >= b: right = min(right, room)
            else: left = min(left, room)
        out.append((splash, max(0.0, 8 - (b - a) - left - right) / 4))
    return out


class Stroke:
    """What one hand strikes at once: when, the keys from a to b, the narrowest place of them, what kind of notes, and what of gestures() it is part of."""
    __slots__ = ('s', 'tick', 'hand', 'a', 'b', 'keys', 'narrow', 'kinds', 'flick', 'ex', 'gesture', 'long', 'holds', 'over', 'splash', 'close', 'up')

    def __init__(self, s, x, holds, gesture):
        self.s, self.tick, self.hand, self.keys, self.kinds, self.holds, self.gesture = s, x.tick, x.hand, [], set(), holds, gesture
        self.flick = self.ex = True
        self.long = self.over = self.up = False
        self.splash = self.close = 0.0

    def close_up(self):
        self.keys.sort()
        self.a, self.b = self.keys[0][0], max(b for _, b in self.keys)
        blocks = []   # what lies side by side is struck as one
        for a, b in self.keys:
            if blocks and a <= blocks[-1][1]: blocks[-1][1] = max(b, blocks[-1][1])
            else: blocks.append([a, b])
        self.narrow = min(b - a for a, b in blocks)

    def at(self, other):
        """Whether it is struck where another one was."""
        return min(self.b, other.b) - max(self.a, other.a) >= SHARE * min(self.b - self.a, other.b - other.a)


def strokes(perf, seconds):
    """The strokes of the left and of the right hand."""
    struck = [x for x in perf.touches if x.kind != 'AIR']
    at = [seconds(x.tick) for x in struck]
    ex = [x.kind == 'CHR' or bool(getattr(x.source, 'ex', False)) for x in struck]
    how = gestures([(s, x.cell, x.cell + x.width, x.kind) for s, x in zip(at, struck)])
    risk = risks([(s, x.cell, x.cell + x.width, e or x.kind == 'FLK') for s, x, e in zip(at, struck, ex)], how)   # (a flick is flicked all the same)
    held = [[(t, y[0], side, x) for x in struck for (t, side, _), y in zip(x.held, x.held[1:] + [(x.end,)]) if side == hand] for hand in (0, 1)]   # from, to, by whom
    for h in held: h.sort(key=lambda z: z[0])
    out, on, nxt = ([], []), [[], []], [0, 0]
    for x, s, e, g, (splash, close) in zip(struck, at, ex, how, risk):
        for h in (0, 1):
            while nxt[h] < len(held[h]) and held[h][nxt[h]][0] < x.tick: on[h].append(held[h][nxt[h]]); nxt[h] += 1
            on[h] = [z for z in on[h] if z[1] > x.tick]
        mine = out[x.hand]
        if not mine or s - mine[-1].s > CHORD:
            mine.append(Stroke(s, x, len(on[x.hand]), g))
        z = mine[-1]
        z.keys.append((x.cell, x.cell + x.width)); z.kinds.add((x.kind, x.air != ''))
        z.gesture = (g[0], min(g[1], z.gesture[1])) if z.gesture[0] == g[0] else ('', 0.0)
        z.flick &= x.kind == 'FLK'; z.ex &= e
        z.long |= bool(x.held); z.up |= x.air in UP
        z.splash += splash; z.close = max(z.close, close)
        for _, _, _, y in on[0] + on[1]:
            c, w = y.source.at(x.tick)
            if min(c + w, x.cell + x.width) - max(c, x.cell) >= 0.5: z.over = True
    for z in out[0] + out[1]: z.close_up()
    return out


def rows(two, chart, seconds):
    """{tick: costs} that come from what both hands strike together, time after time."""
    now = {}
    for z in two[0] + two[1]: now.setdefault(z.tick, []).append(z)
    out, seen, last, turns = {}, set(), [], []   # last: the rows before, as gap, places, places mirrored
    lines = sorted((seconds(l.points[0][0]), seconds(l.points[-1][0])) for l in chart.lines)
    nxt, until, before, was, place = 0, -1.0, None, 9.0, None
    for t in sorted(now):
        s, zs = seconds(t), now[t]
        g = s - before if before is not None else 9.0
        c = out[t] = dict.fromkeys(('steady', 'uneven', 'gallop', 'novel', 'odd', 'column', 'broad', 'shift'), 0.0)
        while nxt < len(lines) and lines[nxt][0] < s: until = max(until, lines[nxt][1]); nxt += 1
        c['under'] = float(until > s)
        turns = turns[-2:] + [(zs[0].hand if len({z.hand for z in zs}) == 1 else 2, g)]
        even = len(turns) > 2 and all({p[0], q[0]} == {0, 1} for p, q in zip(turns, turns[1:])) and abs(g - turns[1][1]) < 0.15 * g + 0.004
        c['steady' if even else 'uneven'] = pace(g)
        if 0.035 < min(g, was) and max(g, was) < SLOW and max(g, was) > 1.3 * min(g, was): c['gallop'] = pace(min(g, was))
        c['odd'] = float(t % 24 != 0 and t % 16 != 0)
        keys = sorted(k for z in zs for k in z.keys)
        middle = [(a + b) / 4 for a, b in keys]   # counted in pairs of keys
        last = last[-2:] + [(round(min(g, 0.5) * 30), tuple(sorted(round(x) for x in middle)), tuple(sorted(round(8 - x) for x in middle)))]
        pattern = min(tuple(r[:2] for r in last), tuple(r[::2] for r in last))   # it or its mirror image: the same
        c['novel'] = float(pattern not in seen)
        seen.add(pattern)
        lo, hi = keys[0][0], max(b for _, b in keys)
        if place:
            share = (min(hi, place[1]) - max(lo, place[0])) / max(hi - lo, place[1] - place[0])
            fast = pace(g) * min(1.0, g / FAST)   # (closer than that no more a second)
            if share >= SHARE:
                c['column'] = fast
                if min(hi - lo, place[1] - place[0]) >= WIDE: c['broad'] = fast
            elif share > 0: c['shift'] = fast
        before, was, place = s, g, (lo, hi)
    return out


def costs(chart, perf, seconds=None):
    """[(seconds, hand, {curve: cost}, stroke or None)] in time order: every stroke, and where long notes turn back (None)."""
    seconds = seconds or clock(chart)
    two = strokes(perf, seconds)
    row = rows(two, chart, seconds)
    lifts = [sorted({seconds(t) for t, side in perf.lifts if side == hand}) for hand in (0, 1)]
    times = [[z.s for z in h] for h in two]
    out = []
    for side in (0, 1):
        last = old = None
        soft, went = 1.0, 0   # of the last stroke: what it counted for; which way the hand was going
        for z in two[side]:
            c = dict.fromkeys(CURVES, 0.0)
            c.update(row[z.tick])
            dt = z.s - last.s if last else 9.0
            much = z.gesture[1] if dt < APART and (z.flick or z.gesture[0] == 'rub') else 0.0   # (of keys swept over that are no flicks only the risk goes)
            before, soft = soft if dt < APART else 1.0, 1 - (1 - SOFT) * much
            for k in ('column', 'broad', 'shift'): c[k] *= soft
            way = 0 if not last or z.at(last) else 1 if z.a + z.b > last.a + last.b else -1
            # Sooner than a hand can strike again it goes on in one motion, one way or on one place: a second of that costs the same, however many notes it takes.
            if dt < FAST and max(z.a - last.b, last.a - z.b) <= REACH and way * went >= 0: soft = min(soft, dt / FAST)
            went = way if dt < FAST else 0
            fast = pace(dt) * soft
            c['press'], c['notes'], c['run'] = soft, float(len(z.keys)), max(0.0, before - soft) / (1 - SOFT)
            c['odd'] *= soft
            if last:
                c['jack' if z.at(last) else 'alt'] = fast
                c['hammer'] = c['jack'] * fast
                if old and not z.at(last) and z.at(old): c['trill'] = fast
                if old and z.s - old.s < 0.5 and abs(z.s - 2 * last.s + old.s) > 0.25 * dt: c['twice'] = fast
                c['change'] = float(z.kinds != last.kinds)
            c['exact'] = 0.0 if z.ex else fast
            c['small'] = max(0.0, 4 - z.narrow) / 2 * soft
            c['splash'], c['close'], c['closing'], c['over'] = z.splash * fast, z.close, z.close * fast, float(z.over)
            c['flickair'], c['start'], c['hold'] = float(z.flick and z.up), float(z.long), float(z.holds)
            k = bisect.bisect_left(lifts[side], z.s - 0.003)
            c['lift'] = float(k < len(lifts[side]) and lifts[side][k] < z.s + 0.003)
            if k: c['land'] = max(0.0, 1 - (z.s - lifts[side][k - 1]) / 0.3) * soft
            k = bisect.bisect_right(times[1 - side], z.s + CHORD)
            if k and z.s - times[1 - side][k - 1] <= CHORD: c['unison'], c['pair'], c['mixed'] = 1.0, fast, float(two[1 - side][k - 1].kinds != z.kinds)
            out.append((z.s, side, c, z))
            old, last = last, z
    for x in perf.touches:
        if x.kind != 'SLD': continue
        c, w = x.source.at(x.tick)
        here, way = c + w / 2, 0.0
        for t in list(range(x.tick + 12, x.end, 12)) + [x.end]:
            c, w = x.source.at(t)
            d = c + w / 2 - here
            if abs(d) < 0.5: continue
            if d * way < 0: out.append((seconds(t), [h for h in x.held if h[0] < t or h is x.held[0]][-1][1], {**dict.fromkeys(CURVES, 0.0), 'turn': 1.0}, None))
            here, way = c + w / 2, d
    out.sort(key=lambda x: (x[0], x[1], x[3] is None))
    return out


def clock(chart):
    known = {}
    return lambda t: known[t] if t in known else known.setdefault(t, chart.seconds(t))


# ---- numbers ----

def part(xs, q):
    """The value a share q of the sorted xs lies below."""
    return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else 0.0


def levels(events, step=1.0):
    """[(seconds, left, right)]: what each hand goes through, WEIGHTS over all curves, every `step` seconds."""
    if not events: return []
    out, load, last = [], [0.0, 0.0], [events[0][0]] * 2
    s, i = events[0][0], 0
    while s < events[-1][0] + step:
        while i < len(events) and events[i][0] <= s:
            u, side, c = events[i][:3]
            load[side] = load[side] * math.exp((last[side] - u) / FADE) + sum(w * c[k] for k, w in WEIGHTS.items())
            last[side] = u
            i += 1
        out.append((s, *(load[h] * math.exp((last[h] - s) / FADE) for h in (0, 1))))
        s += step
    return out


def level(x):
    """The constant that goes with a load."""
    return max(0.0, BASE + SLOPE * math.log(x + 1e-3))


def peaks(events, names):
    """{curve: what its strain, quick to fade, is above at one stroke in ten}."""
    seen = {k: [] for k in names}
    now, last = [dict.fromkeys(names, 0.0) for _ in (0, 1)], [0.0, 0.0]
    for s, side, c, z in events:
        f = math.exp((last[side] - s) / SHORT)
        last[side] = s
        mine = now[side]
        for k in names:
            mine[k] = mine[k] * f + c[k]
            if z: seen[k].append(mine[k])
    return {k: part(sorted(v), 0.9) / SHORT for k, v in seen.items()}


def spread(xs):
    """Entropy in bits: how many different ones there are, by how often they come."""
    n = len(xs)
    return -sum(v / n * math.log2(v / n) for v in Counter(xs).values()) if n else 0.0


def counts(chart, perf, seconds):
    """Numbers of the whole chart that no curve gives."""
    xs = [x for x in perf.touches if x.kind != 'AIR']
    at = [seconds(x.tick) for x in xs]
    ticks = sorted({x.tick for x in xs})
    n = max(1, len(xs))
    start, end = (at[0], at[-1]) if at else (0.0, 0.0)
    long = max(20.0, end - start)
    minutes = long / 60
    share = lambda f: sum(1 for x in xs if f(x)) / n
    out = {'seconds': long, 'CHR': share(lambda x: x.kind == 'CHR'), 'FLK': share(lambda x: x.kind == 'FLK'),
        'width 2': share(lambda x: x.width <= 2), 'width 14': share(lambda x: x.width >= 14), 'kinds': spread([(x.kind, x.air) for x in xs]), 'keys': spread([(round(x.cell), round(x.width)) for x in xs]),
        'lifts': len(perf.lifts) / minutes, 'downs': sum(x.air in ('ADW', 'ADL', 'ADR') for x in xs) / minutes}
    # long notes: how much of the time some are held, two by one hand
    ev = {}
    for x in xs:
        for (t, side, _), y in zip(x.held, x.held[1:] + [(x.end,)]):
            for u, d in ((t, 1), (y[0], -1)): ev.setdefault(u, [0, 0])[side] += d
    now, last = [0, 0], 0.0
    out['held'] = out['held two'] = 0.0
    for t in sorted(ev):
        d = (seconds(t) - last) / long
        last = seconds(t)
        out['held'] += d * (sum(now) > 0)
        out['held two'] += d * (max(now) > 1)
        now = [a + b for a, b in zip(now, ev[t])]
    travel = lambda ps: sum(abs(p[1] + p[2] / 2 - q[1] - q[2] / 2) for p, q in zip(ps, ps[1:]))
    out['slide travel'] = sum(travel(x.source.points) for x in xs if x.kind == 'SLD') / minutes
    # how much one row differs from the next in breadth
    broad = {}
    for x in xs: broad[x.tick] = broad.get(x.tick, 0) + x.width
    broad = [broad[t] for t in ticks]
    out['breadth changes'] = sum(abs(math.log2(b / a)) for a, b in zip(broad, broad[1:]) if a and b) / max(1, len(broad))
    # rhythm
    gaps = [seconds(b) - seconds(a) for a, b in zip(ticks, ticks[1:])]
    by = sorted(gaps)
    for q in (50, 75): out[f'gap {q}'] = part(by, q / 100) if by else 9.0
    steps = [b - a for a, b in zip(ticks, ticks[1:])]
    out['rhythm'] = spread(list(zip(steps, steps[1:]))) - spread(steps) if len(steps) > 1 else 0.0
    out['off beat'] = sum(t % 48 != 0 for t in ticks) / max(1, len(ticks))
    out['rest'] = sum(g for g in gaps if g > 0.6) / long
    run = best = 0.0
    for g in gaps: run = run + g if g <= 0.5 else 0.0; best = max(best, run)
    out['longest run'] = best
    # the thickest stretches, and the end
    for w in (1, 3, 10, 30):
        most, j = [], 0
        for i, s in enumerate(at):
            while j < len(at) and at[j] < s + w: j += 1
            most.append((j - i) / w)
        most.sort()
        if w == 1: out['in 1 s'] = part(most, 0.9)
        else: out[f'in {w} s'] = most[-1] if most else 0.0
    out['ending'] = sum(s > end - 20 for s in at) / 20 / max(len(xs) / long, 0.01)
    # tempo and AIR
    tempi = {}
    for (t, v), (u, _) in zip(chart.bpms, chart.bpms[1:] + [(None, 0)]):
        a, b = seconds(t), end if u is None else min(seconds(u), end)
        tempi[v] = tempi.get(v, 0.0) + max(0.0, b - a)
    out['tempo'] = max(tempi, key=tempi.get, default=120.0)
    out['air travel'] = sum(travel(l.points) for l in chart.lines) / minutes
    out['crush'] = sum(1 + (z.duration // z.interval if z.interval < 38400 else 0) for z in chart.crushes if z.interval) / minutes
    return out


# Part of the level, but as numbers of their own they add nothing.
SKIP = ('twice', 'hold', 'over', 'under', 'close', 'steady', 'odd')
TOLD = tuple(k for k in CURVES if k not in SKIP)
STAGES = (12.5, 13.5, 14.5, 15.5)


def features(chart, perf):
    """{name: number} for the regression: finite for any chart. 'level ...' in constants, or the share of the time above one;
    '<curve> each' a stroke, '<curve> peak' (one stroke in ten is above it); the rest from counts()."""
    seconds = clock(chart)
    events = costs(chart, perf, seconds)
    n = max(1, sum(e[3] is not None for e in events))
    struck = max(1.0, sum(e[2]['press'] for e in events))   # strokes, one that is only taken along for its part
    out = {}
    load = [math.hypot(a, b) for _, a, b in levels(events)] or [0.0]
    out['level'] = level((sum((x + 1e-3) ** POWER for x in load) / len(load)) ** (1 / POWER))
    by = sorted(load)
    for q in (50, 75, 90, 97): out[f'level {q}'] = level(part(by, q / 100))
    total = [0.0]
    for x in load: total.append(total[-1] + x)
    for w in (5, 15, 40): out[f'level best {w} s'] = level(max(total[min(i + w, len(load))] - total[i] for i in range(max(1, len(load) - w + 1))) / min(w, len(load)))
    out['level ending'] = level(sum(load[-20:]) / len(load[-20:]))
    for x in STAGES: out[f'level over {x}'] = sum(level(v) > x for v in load) / len(load)
    for k in TOLD: out[f'{k} each'] = sum(e[2][k] for e in events) / (n if k == 'press' else struck)
    for k, v in peaks(events, TOLD).items(): out[f'{k} peak'] = v
    out.update(counts(chart, perf, seconds))
    return {k: float(v) for k, v in out.items()}


def lifted(chart, perf, seconds):
    """costs() as curve() and places() take them. Where one hand goes up while the other strikes a chord alone, again and again
    (patterns.alone()), perf has the way of least work, which has to be learnt by heart; few players do, the others lift both
    hands and bring them down on each chord (强抬). So the hands land there both, and once more where an AIR line goes on over the
    chord: they go up to it again. features() counts perf's way: how much of this a chart has says nothing on its constant."""
    events, view = costs(chart, perf, seconds), View(chart, perf)
    lands = {}   # tick: seconds since the hands went up
    for i, _ in (x for run in alone(view) for x in run):
        r, below, on = view.rows[i:i + 3]
        lands[below[0].t] = below[0].s - r[0].s
        if any(l.points[0][0] == r[0].t and l.points[-1][0] > below[0].t for l in chart.lines): lands.setdefault(on[0].t, on[0].s - below[0].s)
    if not lands: return events
    out, struck = [], set()
    for s, side, c, z in events:
        if z and z.tick in lands: c = {**c, 'land': max(c['land'], 1 - lands[z.tick] / 0.3)}; struck.add((z.tick, side))
        out.append((s, side, c, z))
    out += [(seconds(t), side, {**dict.fromkeys(CURVES, 0.0), 'land': 1 - g / 0.3}, None) for t, g in lands.items() for side in (0, 1) if (t, side) not in struck]
    return sorted(out, key=lambda x: (x[0], x[1], x[3] is None))


def curve(chart, perf, step=0.5):
    """[(seconds, {'level': of both hands together, 'left', 'right'})] in constants, to draw."""
    return [(s, {'level': level(math.hypot(a, b)), 'left': level(a), 'right': level(b)}) for s, a, b in levels(lifted(chart, perf, clock(chart)), step)]


def places(chart, perf, many=3, width=8, short=3):
    """The hardest stretches of `width` seconds: [(from tick, to tick, level)], hardest first, none over another. If the highest
    point of curve() is in none of them, the last of them gives way to the `short` seconds up to that point, with the level there.
    Fewer than three are the first of three, so that the hardest one is the same however many are asked for.
    In official charts the hardest stretch stands 1.0 above the constant, 0.6 where all is about as hard and 1.5 where little else is."""
    asked, many = many, max(many, 3)
    seconds = clock(chart)
    events = lifted(chart, perf, seconds)
    load = [(s, math.hypot(a, b)) for s, a, b in levels(events)]
    spans = sorted(((sum(x for _, x in load[i:i + width]) / width, load[i][0]) for i in range(max(1, len(load) - width + 1) if load else 0)), reverse=True)
    ticks = sorted((e[0], e[3].tick) for e in events if e[3])
    out = []
    for x, s in spans:
        inside = [t for u, t in ticks if s <= u < s + width]
        if inside and all(inside[-1] < a or b < inside[0] for a, b, _ in out): out.append((inside[0], inside[-1], level(x)))
        if len(out) == many: break
    if not out: return out
    x, top = max((math.hypot(a, b), s) for s, a, b in levels(events, 0.25))
    last = max(t for u, t in ticks if u <= top)
    if not any(a <= last <= b for a, b, _ in out):
        out = out[:many - 1]
        begun = max((b for _, b, _ in out if b < last), default=-1)
        out.append((min(t for u, t in ticks if u > top - short and t > begun), last, level(x)))
    return sorted(out, key=lambda p: -p[2])[:asked]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('charts', nargs='+'); ap.add_argument('--numbers', action='store_true', help='all that features() gives')
    a = ap.parse_args()
    for path in a.charts:
        chart = load_c2s(path)
        perf = perform(chart)
        numbers = features(chart, perf)
        print(f"{path}: level {numbers['level']:.2f}, {sum(x.kind != 'AIR' for x in perf.touches)} notes in {numbers['seconds']:.0f} s; hardest " + ', '.join(f'{b / RES:.1f}-{e / RES:.1f} ({x:.1f})' for b, e, x in places(chart, perf)))
        if a.numbers:
            for k, v in numbers.items(): print(f'  {k:20} {v:.4g}')


if __name__ == '__main__':
    main()
