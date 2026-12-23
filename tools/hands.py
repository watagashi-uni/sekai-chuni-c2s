"""Plays a c2s with two hands, to find what two hands cannot do.

  hands.py chart.c2s ...            the places no way of playing gets through, and the tight ones
  hands.py --quiet chart.c2s ...    a count per chart only

check.py looks for patterns that are often wrong. This plays the chart instead:
time by time it gives every note to the left or the right hand and keeps the
cheapest ways (a beam), under these limits:

- A hand touches what it strikes or holds somewhere in a window of HAND keys,
  holding long notes or not: a little finger on one, the thumb on another.
  How fast it strikes off a long note it holds is not limited (official charts
  hold both edges under 1/16 chords); a long run of such keys is check.py's.
- A hand slides over the keys, rubs, strikes what it passes: it moves fast (LEAP).
- An up-AIR is struck and lifted at once: the hand touches nothing on the floor
  for AIR_DOWN. Up there it still flicks up again (AIR stairs), goes up off the
  notes AIR lines start from, touches notes on its way up off flicked ends, or
  comes down with a down-flick.
- A long note on the floor is never let go of, not for a moment: the hand that
  holds one does not go up. The other hand does the AIR, if it is free; or takes
  the long note over first, alone or along with its own where all of them fit in
  one hand (多指换条); or all that hand holds ends within ROLL, each end flicked
  up (a hand that peels off a stack in one roll).
- AIR lines ask for nothing more: their hold is not judged strictly, both hands
  may play the floor below, taking turns to go up. Plates take any motion.

A place is reported where every way breaks a limit: what is asked there and
the limit. What official charts do is the measure: tools/hands.py over the
official MASTER/ULTIMA should report (nearly) nothing.
"""
import argparse
import itertools
import sys
from c2s import RES, Long, Note, load_c2s

HAND = 9           # keys a hand covers at once: the gap between the nearest edges of what it touches is under this
HOLD_REACH = HAND  # keys a hand covers while it holds long notes: a little finger on one, the thumb on another
WIDE = 8           # a long note this wide can be held by either hand, and changes hands
AIR_DOWN = 0.03    # seconds a hand is in the air after it lifts, before it can come down (struck and lifted at once)
LEAP = ((0.03, 5), (0.06, 10), (0.1, 16))   # under so many seconds, at most so many keys (a hand slides over the keys)
BEAM = 24
SLIDE_AREA = 3 / 60  # seconds: a SLIDE is held where it is or was or will be this near in time
                     # (JudgeTiming.ini [SLIDE.xx] AREA_FAST -3 / AREA_LATE 3 frames): one that
                     # swings fast is held over the stretch it swings across
UP = ('AIR', 'AUL', 'AUR')   # ADW ADL ADR bring a hand down: nothing to lift
TIGHT = 0.85       # a move this close to its limit is tight
HANDOVER = 0.1     # seconds a hand has been free before it takes over a long note
ROLL = 0.15        # long notes that all end this soon are let go of in one roll, each end flicked up
CHECK = 24         # ticks: how often the hands may change who holds what while long notes go on
LET_GO = 0.02      # a long note that ends this soon after is let go of with what the hand does now
LINE_GRACE = 0.06  # seconds after an AIR line starts by which a hand is up (it may sweep on before)


def allowed(dt):
    for seconds, keys in LEAP:
        if dt < seconds: return keys
    return 99


class Hand:
    __slots__ = ('holds', 'air', 'span', 'last')

    def __init__(self, holds=(), air=-1.0, span=None, last=-9.0):
        self.holds, self.air, self.span, self.last = holds, air, span, last   # air: in the air until (seconds)

    def copy(self): return Hand(self.holds, self.air, self.span, self.last)

    def key(self): return (self.holds, round(self.air, 2), None if self.span is None else (round(self.span[0]), round(self.span[1])))


def requirements(chart):
    """By tick: notes to strike (a, b, air, long index or None), long notes that end,
    things to do in the air, AIR lines that start (their end, and whether they land)."""
    ev = {}
    get = lambda t: ev.setdefault(t, {'strike': [], 'end': [], 'up': 0, 'airspan': []})
    starts = [(l.points[0][0], l.points[0][1], l.points[0][1] + l.points[0][2]) for l in chart.lines]
    # and long-note ends flicked up: a note struck there then is touched on the way up (a rising wave)
    starts += [(l.last, l.points[-1][1], sum(l.points[-1][1:3])) for l in chart.longs if l.air in UP]
    takeoff = lambda t, c, w: any(abs(t - a) <= 2 and x < c + w and c < y for a, x, y in starts)
    for n in chart.notes:
        if n.kind == 'AIR': get(n.tick)['up'] += 1
        else: get(n.tick)['strike'].append((n.cell, n.cell + n.width, n.air, None, n.kind, takeoff(n.tick, n.cell, n.width)))
    for i, l in enumerate(chart.longs):
        if l.kind == 'GUIDE': continue
        c, w = l.points[0][1:3]
        get(l.tick)['strike'].append((c, c + w, '', i, 'HXD' if l.ex else 'HLD', False))
        get(l.last)['end'].append(i)
    lands = [(n.tick, n.cell, n.width) for n in chart.notes] + [(l.tick, *l.points[0][1:3]) for l in chart.longs]
    # An AIR line asks for a hand in the air over its length, any hand: the sensors
    # above the field do not know which. Lines that overlap are one hand up.
    spans = []
    for line in chart.lines:
        a, b = line.points[0][0], line.points[-1][0]
        x, w = line.points[-1][1:3]
        land = any(abs(t - b) <= 2 and c < x + w and c + cw > x for t, c, cw in lands)
        start = a
        while start < b and chart.seconds(start) - chart.seconds(a) < LINE_GRACE: start += 1
        if start < b: spans.append([start, b, land])
    merged = []
    for a, b, land in sorted(spans):
        if merged and a <= merged[-1][1]:
            if b > merged[-1][1]: merged[-1][1:] = [b, land]
        else: merged.append([a, b, land])
    for a, b, land in merged: get(a)['airspan'].append((b, land))
    # (Moments inside long notes, for the hands to pass them on as they move: slides that come together.)
    for l in chart.longs:
        if l.kind != 'GUIDE':
            for t in range(l.tick + CHECK, l.last - 1, CHECK): get(t)
    # (Plates ask for nothing: any motion of the hands near them is taken.)
    return ev


def along(l, ticks):
    """[l.at(t) for t in ticks], which go up: a piece at a time, as at() looks for the piece from the start."""
    out, k, piece = [], 0, None
    for t in ticks:
        while t > l.points[k + 1][0] and k + 2 < len(l.points): k, piece = k + 1, None
        piece = piece or Long(l.kind, l.points[k:k + 2], ease=l.ease[k:k + 1])
        out.append(piece.at(t))
    return out


def play(chart, beam=BEAM, trace=None, comfort=None, path=None):
    """The best way found, and what it could not do: [(tick, what)], [(tick, what)] tight.

    comfort: what a way costs a player beside the limits (fingers.Comfort); without it
    only what the hands travel and whether they cross count. path: a list, which gets
    the best way: (tick, hand of each of requirements()'s strikes, (left, right) after it, its cost so far)."""
    S = {}
    sec = lambda t: S.setdefault(t, chart.seconds(t))
    longs = chart.longs
    ev = requirements(chart)
    if comfort: comfort.prepare(ev)
    import bisect
    sampled, areas = {}, {}
    def area(i, t):
        if (i, t) not in areas: areas[i, t] = spans_at(i, t)
        return areas[i, t]
    def spans_at(i, t):
        """(a, b): the keys that hold long note i at t."""
        l = longs[i]
        if l.kind != 'SLD':
            c, w = l.at(t); return c, c + w
        if i not in sampled:
            ticks = range(l.tick, l.last + 1, 2)
            sampled[i] = ([sec(u) for u in ticks], along(l, ticks))
        xs, ps = sampled[i]
        now = sec(t)
        lo, hi = bisect.bisect_left(xs, now - SLIDE_AREA), bisect.bisect_right(xs, now + SLIDE_AREA)
        near = ps[lo:hi] or [l.at(t)]
        return min(c for c, w in near), max(c + w for c, w in near)
    rising = {l.points[0][0] for l in chart.lines}   # ticks AIR lines go up from: a long note ending there is let go of upwards
    states = [(0.0, (Hand(), Hand()), (), (), None, comfort and comfort.start())]   # cost, (left, right), broken, tight, (previous state, tick, way, up), what comfort remembers
    since = comfort and comfort.resume()   # (a second search goes on from where it differs from the first)
    if since: states = since[1]
    look = lambda st: (st[1][0].key(), st[1][1].key(), comfort and comfort.key(st[5]))   # ways that look the same go on the same
    for t in sorted(ev):
        if since and t < since[0]: continue
        if comfort: comfort.save(t, states)
        e, s = ev[t], sec(t)
        strikes = e['strike']
        nxt, clean = [], False
        for state in states:
            cost, (L, R), broken, tight, _, memory = state
            if comfort:   # nothing it leads to costs less than itself: are there enough ways already?
                ahead = [x for x in nxt if x[0] <= cost]
                if len(ahead) >= beam and len({look(x) for x in ahead}) >= beam: break
            base = [L.copy(), R.copy()]
            touched = [[], []]   # (a, b) each hand let go of or struck now: what an AIR line can rise from
            lifting = []         # hands that lift off the end of a long note now (after what they strike now)
            for side, h in enumerate(base):
                gone = tuple(i for i in h.holds if longs[i].last <= t)
                if gone:
                    h.holds = tuple(i for i in h.holds if i not in gone)
                    if any(longs[i].air in UP for i in gone): lifting.append(side)
                    end = longs[gone[0]].points[-1]
                    h.span, h.last = (end[1], end[1] + end[2]), s - 0.05   # it has been there
                    touched[side] += [(longs[i].points[-1][1], sum(longs[i].points[-1][1:3])) for i in gone]
            # A long note held by one hand may be taken over by the other, free one, onto where it is now.
            bases = [(base, 0)]
            for side in (0, 1):
                h, o = base[side], base[1 - side]
                if h.holds and not o.holds and o.air <= s and s - o.last > HANDOVER:
                    hh, oo = h.copy(), o.copy()
                    oo.holds, hh.holds = h.holds, ()
                    c, w = longs[h.holds[0]].at(t)
                    oo.span, oo.last = (c, c + w), s
                    hh.span, hh.last = (c, c + w), s
                    bases.append(([hh, oo] if side == 0 else [oo, hh], 4))
                # Or by the other hand's other fingers, holding its own as well, if all of them lie
                # within one hand (a little finger on one, the thumb on the other): 多指换条.
                elif h.holds and o.holds and o.air <= s:
                    spans = [area(i, t) for i in o.holds + h.holds]
                    narrow = [x for x in spans if x[1] - x[0] < WIDE] or spans[:1]
                    if max(a for a, b in narrow) - min(b for a, b in narrow) <= HAND - 1:
                        hh, oo = h.copy(), o.copy()
                        oo.holds, hh.holds = o.holds + h.holds, ()
                        mine_now = [area(i, t) for i in h.holds]
                        # it is free anywhere over what it covered: where it struck last, and those long notes
                        if h.span: mine_now.append(h.span)
                        hh.span, hh.last = (min(a for a, b in mine_now), max(b for a, b in mine_now)), s
                        bases.append(([hh, oo] if side == 0 else [oo, hh], 2))
            # Or one of them alone, to the other hand: long notes that move apart are shared out.
            for side in (0, 1):
                h, o = base[side], base[1 - side]
                if len(h.holds) < 2 or o.air > s: continue
                # (With comfort only an outer one of them goes over, and a stack in one place is one.)
                place = lambda i: area(i, t)
                for i in dict.fromkeys((min(h.holds, key=place), max(h.holds, key=place))) if comfort else h.holds:
                    lot = tuple(k for k in h.holds if place(k) == place(i)) if comfort else (i,)
                    spans = [area(k, t) for k in o.holds + (i,)]
                    narrow = [x for x in spans if x[1] - x[0] < WIDE] or spans[:1]
                    if max(a for a, b in narrow) - min(b for a, b in narrow) > HAND - 1: continue
                    hh, oo = h.copy(), o.copy()
                    hh.holds, oo.holds = tuple(k for k in h.holds if k not in lot), o.holds + lot
                    c, w = longs[i].at(t)
                    if h.span: hh.span = (min(h.span[0], c), max(h.span[1], c + w))
                    if not o.holds: c, w = longs[i].at(t); oo.span, oo.last = (c, c + w), s
                    bases.append(([hh, oo] if side == 0 else [oo, hh], 2))
            # And two that lie over each other may change hands (Slide换手).
            if comfort and base[0].holds and base[1].holds:
                l, r = ({area(i, t): i for i in h.holds} for h in base)
                for p, q in itertools.product(l, r) if len(l) < 3 > len(r) else ():
                    if min(p[1], q[1]) - max(p[0], q[0]) < 1: continue
                    both = [h.copy() for h in base]
                    lot = [tuple(i for i in h.holds if area(i, t) == k) for h, k in zip(base, (p, q))]
                    for h, mine, new in zip(both, lot, lot[::-1]): h.holds = tuple(i for i in h.holds if i not in mine) + new
                    bases.append((both, 1))
            ways = list(itertools.product((0, 1), repeat=len(strikes))) if len(strikes) <= 8 else [tuple(int(st[0] + st[1] > 16) for st in strikes)]
            if comfort: ways = comfort.ways(t, strikes, ways)
            if comfort:   # (whatever way they came to it)
                for h in itertools.chain(*(b for b, _ in bases)): h.holds = tuple(sorted(h.holds))
            for (start, extra), way in itertools.product(bases, ways):
                hs = list(start)   # (copied when something changes)
                hit = [list(touched[0]), list(touched[1])]
                bad, tt, add = [], [], float(extra)
                up_now = []
                for side in (0, 1):
                    h = hs[side]
                    mine = [st for st, w in zip(strikes, way) if w == side]
                    if not mine: continue
                    h = hs[side] = h.copy()
                    if h.air > s + 1e-6:
                        # Up in the air, a hand still does what an AIR asks: more up-flicks on its way
                        # up (AIR stairs), and the notes AIR lines go up from; a down-flick brings it
                        # down, onto whatever is struck there with it.
                        if any(st[2] and st[2] not in UP for st in mine): h.air = s
                        elif all((st[2] and st[3] is None) or st[5] for st in mine):
                            h.span, h.last = (min(st[0] for st in mine), max(st[1] for st in mine)), s
                            if any(st[2] in UP for st in mine): h.air = max(h.air, s + AIR_DOWN)   # still rising
                            continue
                        else: bad.append('strikes while it is in the air'); continue
                    held = [area(i, t) for i in h.holds]
                    need = [(a, b) for a, b, *_ in mine] + held
                    reach = HOLD_REACH if held or (any(st[3] is not None for st in mine) and len(need) > 1) else HAND
                    narrow = [x for x in need if x[1] - x[0] < WIDE] or need[:1]
                    if len(narrow) > 1 and max(a for a, b in narrow) - min(b for a, b in narrow) > reach - 1:
                        bad.append(f'one hand to {sorted((round(a), round(b)) for a, b in need)}')
                    if h.span is not None and not held:
                        x, y = h.span
                        gap = max([max(0.0, a - y, x - b) for a, b in need])
                        dt = s - h.last   # it moves while it is in the air as well
                        lim = allowed(dt)
                        if gap > lim: bad.append(f'leaps {gap:.0f} keys in {dt:.3f}s')
                        elif lim < 99 and gap > TIGHT * lim: tt.append(f'leaps {gap:.0f} keys in {dt:.3f}s')
                        add += gap
                    lo, hi = need[0] if len(need) == 1 else (min(a for a, b in need), max(b for a, b in need))
                    h.span, h.last = ((lo, hi) if hi - lo <= HAND else ((lo + hi) / 2 - 2, (lo + hi) / 2 + 2)), s
                    h.holds = h.holds + tuple(st[3] for st in mine if st[3] is not None)
                    hit[side] += [(a, b) for a, b, *_ in mine]
                    # (a hand already up on an AIR line does what an AIR asks: the sensors do not know which hand)
                    # A long note is never let go of: a hand that still holds one does not go up.
                    # (The other hand takes it over first, with other fingers, if it can.)
                    if any(st[2] in UP for st in mine): up_now.append(side)
                # Who goes up for an AIR: any hand will do, the sensors do not know which. One
                # already up flicks again; else the hand of the note, if it holds nothing on (or
                # all it holds ends in one roll, each end flicked); else the other, if it is free.
                if up_now or lifting: hs = [h.copy() for h in hs]
                for sd in sorted(set(up_now + lifting)):
                    o = hs[1 - sd]
                    if o.air > s: o.air = max(o.air, s + AIR_DOWN); continue
                    keeps = lambda h: any(ROLL < sec(longs[i].last) - s for i in h.holds) or (
                        any(sec(longs[i].last) - s > LET_GO for i in h.holds) and not any(longs[i].air in UP or longs[i].last in rising for i in h.holds))
                    if not keeps(hs[sd]): hs[sd].air = max(hs[sd].air, s + AIR_DOWN)
                    elif not keeps(o): o.air = max(o.air, s + AIR_DOWN)
                    else: bad.append('lifts while it holds a long note')
                if not bad: clean = True
                elif comfort and clean: continue   # (some way does it)
                # crossed hands cost a little
                if hs[0].span and hs[1].span and (hs[0].span[0] + hs[0].span[1]) > (hs[1].span[0] + hs[1].span[1]) + 4: add += 3
                if e['up'] and not any(h.air > s for h in hs):
                    # an AIR on nothing: a hand that holds nothing goes up (one that strikes now: struck, then up)
                    free = [k for k in (0, 1) if not any(sec(longs[i].last) - s > LET_GO for i in hs[k].holds)]
                    if not free: bad.append('nothing free to go up')
                    else:
                        k = min(free, key=lambda k: any(w == k for w in way))
                        hs[k] = hs[k].copy()
                        hs[k].air = max(hs[k].air, s + AIR_DOWN)
                # (AIR lines ask for nothing more: their hold is not judged strictly, a hand may leave
                # them a while and both may play the floor below, taking turns to go up.)
                kept = None
                if comfort: add, kept = comfort.step(memory, t, s, strikes, way, start, hs, len(tt), add)
                nxt.append((cost + add + 1000 * len(bad), tuple(hs), broken + tuple((t, x) for x in bad) if bad else broken, tight + tuple((t, x) for x in tt) if tt else tight, (state, t, way, None), kept))
        nxt.sort(key=lambda x: x[0])
        seen, states = set(), []
        for st in nxt:
            k = look(st)
            if k in seen: continue
            seen.add(k); states.append(st)
            if len(states) >= beam: break
    best = states[0]
    if path is not None:
        st = best
        while st[4]: path.append((st[4][1], st[4][2], st[1], st[0])); st = st[4][0]
        path.reverse()
    if trace:
        steps, st = [], best
        while st[4]: steps.append(st); st = st[4][0]
        for st in reversed(steps):
            prev, t, way, sd = st[4]
            if not trace[0] <= t / RES <= trace[1]: continue
            hand = lambda h: f"{'up ' if h.air > sec(t) else ''}{'holds ' + str([round(x) for i in h.holds for x in longs[i].at(t)]) if h.holds else ''} at {None if h.span is None else tuple(round(x) for x in h.span)}"
            print(f'  {t / RES:.3f} ' + ' '.join(f"{'LR'[w]}:{round(a)}-{round(b)}{x[2] and ' ' + x[2]}" for x, w in zip(ev[t]['strike'], way) for a, b in [x[:2]])
                  + (f" | up the AIR line: {'LR'[sd]}" if ev[t]['airspan'] and sd is not None else '') + f"  || L {hand(st[1][0])}  R {hand(st[1][1])}")
    return list(best[2]), list(best[3])


def rubbed(chart):
    """[(tick, what)]: heads a moving long note sweeps over just before they come, left
    plain. The hand that follows it touches their keys early, which CHUNITHM takes for
    the note: an ATTACK where PJSK waits (スーサイドパレヱド 27.25). draft.py's guard()
    makes them ExTAPs; this finds any a song script has left or put back."""
    from draft import SWEPT_SECONDS
    out = []
    slides = [l for l in chart.longs if l.kind == 'SLD']
    heads = [(n.tick, n.cell, n.width, n) for n in chart.notes if n.kind == 'TAP']
    heads += [(l.tick, *l.points[0][1:3], l) for l in chart.longs if l.kind != 'GUIDE' and not l.ex]
    for t, c, w, n in heads:
        for l in slides:
            if l is n or not l.tick < t <= l.last + 4: continue
            way = [l.at(u) for u in range(l.tick, min(l.last, t) + 1) if chart.seconds(t) - chart.seconds(u) <= SWEPT_SECONDS]
            if not way: continue
            moved = max(max(a for a, v in way) - min(a for a, v in way), max(a + v for a, v in way) - min(a + v for a, v in way))
            if moved >= 0.8 and max(min(a + v, c + w) - max(a, c) for a, v in way) >= 0.8:
                out.append((t, f'{n.kind} {c:g}-{c + w:g} is swept over by a slide just before: the hand touches it early (an ExTAP?)'))
                break
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('charts', nargs='+'); ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--trace', nargs=2, type=float, metavar=('FROM', 'TO'), help='how the best way plays these measures')
    a = ap.parse_args()
    at = lambda t: f'{t / RES:.3f}'
    for path in a.charts:
        chart = load_c2s(path)
        broken, tight = play(chart, trace=a.trace)
        rubs = rubbed(chart)
        print(f'{path}: {len(broken)} not playable, {len(tight)} tight, {len(rubs)} brushed')
        if a.quiet: continue
        for t, what in broken: print(f'  {at(t)} {what}')
        for t, what in tight: print(f'  {at(t)} tight: {what}')
        for t, what in rubs: print(f'  {at(t)} brushed: {what}')


if __name__ == '__main__':
    main()
