"""Plays a c2s with two hands, to find what two hands cannot do.

  hands.py chart.c2s ...            the places no way of playing gets through, and the tight ones
  hands.py --quiet chart.c2s ...    a count per chart only

check.py looks for patterns that are often wrong. This plays the chart instead:
time by time it gives every note to the left or the right hand and keeps the
cheapest ways (a beam), under these limits:

- A hand touches what it strikes or holds somewhere in a window of HAND keys
  (thumb to little finger, flat); one that holds a long note keeps HOLD_REACH,
  and strikes further than NEAR keys off it only every STRETCH seconds.
- A hand that moves between two touches goes so many keys in so much time (LEAP).
- A hand lifted off (an up-AIR, a plate, an AIR line) is in the air: it touches
  nothing on the floor until AIR_DOWN after it, or until its line ends. Up there
  it still does what an AIR asks: more up-flicks (AIR stairs), or a down-flick,
  which brings it down.
- A long note is held by one hand from its head to its end, which cannot go up
  meanwhile. The other hand may take it over when it is free, or hold it along
  with its own where the two lie on each other; a broad one is passed on when the
  hand that holds it flicks up.
- An AIR line needs a hand up over its length (any hand: the sensors do not know
  which); a plate or an AIR on nothing needs one free.

A place is reported where every way breaks a limit: what is asked there and
the limit. What official charts do is the measure: tools/hands.py over the
official MASTER/ULTIMA should report (nearly) nothing.
"""
import argparse
import itertools
import sys
from c2s import RES, load_c2s

HAND = 11          # keys a hand covers at once
HOLD_REACH = 8     # keys a hand covers while it holds a long note (it plays on with its other fingers)
WIDE = 8           # a long note this wide can be held by either hand, and changes hands
AIR_DOWN = 0.08    # seconds a hand is in the air after it lifts, before it can come down
LEAP = ((0.04, 3), (0.075, 5), (0.12, 8), (0.17, 11))   # under so many seconds, at most so many keys
BEAM = 24
UP = ('AIR', 'AUL', 'AUR')   # ADW ADL ADR bring a hand down: nothing to lift
TIGHT = 0.85       # a move this close to its limit is tight
NEAR = 2           # keys off a held long note the other fingers strike at any speed
STRETCH = 0.15     # seconds at least between strikes further off it, by the hand that holds
HANDOVER = 0.1     # seconds a hand has been free before it takes over a long note
LINE_GRACE = 0.06  # seconds after an AIR line starts by which a hand is up (it may sweep on before)


def allowed(dt):
    for seconds, keys in LEAP:
        if dt < seconds: return keys
    return 99


def apart(spans, a, b):
    """How far the keys [a, b] lie from the nearest of the spans (0 inside)."""
    return min(max(0.0, a - y, x - b) for x, y in spans)


class Hand:
    __slots__ = ('holds', 'air', 'span', 'last', 'stretch')

    def __init__(self, holds=(), air=-1.0, span=None, last=-9.0, stretch=-9.0):
        self.holds, self.air, self.span, self.last = holds, air, span, last   # air: in the air until (seconds)
        self.stretch = stretch   # when it last struck away from the long note it holds

    def copy(self): return Hand(self.holds, self.air, self.span, self.last, self.stretch)

    def key(self): return (self.holds, round(self.air, 2), None if self.span is None else (round(self.span[0]), round(self.span[1])))


def requirements(chart):
    """By tick: notes to strike (a, b, air, long index or None), long notes that end,
    things to do in the air, AIR lines that start (their end, and whether they land)."""
    ev = {}
    get = lambda t: ev.setdefault(t, {'strike': [], 'end': [], 'up': 0, 'airspan': []})
    for n in chart.notes:
        if n.kind == 'AIR': get(n.tick)['up'] += 1
        else: get(n.tick)['strike'].append((n.cell, n.cell + n.width, n.air, None, n.kind))
    for i, l in enumerate(chart.longs):
        if l.kind == 'GUIDE': continue
        c, w = l.points[0][1:3]
        get(l.tick)['strike'].append((c, c + w, '', i, 'HXD' if l.ex else 'HLD'))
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
    for z in chart.crushes:
        if not z.interval: continue
        steps = [0] if z.interval >= 38400 else range(0, z.duration + 1, z.interval)
        for k in steps: get(z.tick + k)['up'] = max(get(z.tick + k)['up'], 1)
    return ev


def play(chart, beam=BEAM, trace=None):
    """The best way found, and what it could not do: [(tick, what)], [(tick, what)] tight."""
    S = {}
    sec = lambda t: S.setdefault(t, chart.seconds(t))
    longs = chart.longs
    ev = requirements(chart)
    states = [(0.0, (Hand(), Hand()), (), (), None)]   # cost, (left, right), broken, tight, (previous state, tick, way, up)
    for t in sorted(ev):
        e, s = ev[t], sec(t)
        strikes = e['strike']
        nxt = []
        for state in states:
            cost, (L, R), broken, tight, _ = state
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
                    bases.append(([hh, oo] if side == 0 else [oo, hh], 4))
                # Long notes that lie on what the other hand holds are held by it as well.
                elif h.holds and o.holds and o.air <= s:
                    theirs = [(c, c + w) for c, w in (longs[i].at(t) for i in o.holds)]
                    if all(apart(theirs, c, c + w) <= 0.5 for c, w in (longs[i].at(t) for i in h.holds)):
                        hh, oo = h.copy(), o.copy()
                        oo.holds, hh.holds = o.holds + h.holds, ()
                        bases.append(([hh, oo] if side == 0 else [oo, hh], 1))
            ways = list(itertools.product((0, 1), repeat=len(strikes))) if len(strikes) <= 8 else [tuple(int(st[0] + st[1] > 16) for st in strikes)]
            for (start, extra), way in itertools.product(bases, ways):
                hs = [h.copy() for h in start]
                hit = [list(touched[0]), list(touched[1])]
                bad, tt, add = [], [], float(extra)
                for side in (0, 1):
                    h = hs[side]
                    mine = [st for st, w in zip(strikes, way) if w == side]
                    if not mine: continue
                    if h.air > s + 1e-6:
                        # Up in the air, a hand still does what an AIR asks: more up-flicks on its way
                        # up (AIR stairs), or a down-flick, which brings it down onto the floor.
                        if all(st[2] and st[3] is None for st in mine):
                            if any(st[2] not in UP for st in mine): h.air = s
                            h.span, h.last = (min(st[0] for st in mine), max(st[1] for st in mine)), s
                            continue
                        bad.append('strikes while it is in the air'); continue
                    held = [(c, c + w) for c, w in (longs[i].at(t) for i in h.holds)]
                    need = [(a, b) for a, b, *_ in mine] + held
                    reach = HOLD_REACH if held or (any(st[3] is not None for st in mine) and len(need) > 1) else HAND
                    narrow = [x for x in need if x[1] - x[0] < WIDE] or need[:1]
                    if max(a for a, b in narrow) - min(b for a, b in narrow) > reach - 1:
                        bad.append(f'one hand to {sorted((round(a), round(b)) for a, b in need)}')
                    if held:
                        far = [st for st in mine if st[3] is None and apart(held, st[0], st[1]) > NEAR]
                        if far:
                            if s - h.stretch < STRETCH: bad.append(f'strikes {round(far[0][0])}-{round(far[0][1])}, off the long note it holds, {s - h.stretch:.3f}s after the last')
                            h.stretch = s
                    if h.span is not None and not held:
                        gap = max(apart([h.span], a, b) for a, b in need)
                        dt = s - h.last   # it moves while it is in the air as well
                        lim = allowed(dt)
                        if gap > lim: bad.append(f'leaps {gap:.0f} keys in {dt:.3f}s')
                        elif lim < 99 and gap > TIGHT * lim: tt.append(f'leaps {gap:.0f} keys in {dt:.3f}s')
                        add += gap
                    lo, hi = min(a for a, b in need), max(b for a, b in need)
                    h.span, h.last = ((lo, hi) if hi - lo <= HAND else ((lo + hi) / 2 - 2, (lo + hi) / 2 + 2)), s
                    h.holds = h.holds + tuple(st[3] for st in mine if st[3] is not None)
                    hit[side] += [(a, b) for a, b, *_ in mine]
                    # (a hand already up on an AIR line does what an AIR asks: the sensors do not know which hand)
                    if any(st[2] in UP for st in mine) and not hs[1 - side].air > s:
                        keep = [i for i in h.holds if longs[i].last > t and not any(st[3] == i for st in mine)]
                        other = hs[1 - side]
                        if keep and all(longs[i].at(t)[1] >= WIDE for i in keep) and not other.holds and other.air <= s:
                            other.holds, h.holds = other.holds + tuple(keep), tuple(i for i in h.holds if i not in keep)
                        elif keep: bad.append('lifts while it holds a long note')
                        h.air = max(h.air, s + AIR_DOWN)
                for sd in lifting: hs[sd].air = max(hs[sd].air, s + AIR_DOWN)
                # crossed hands cost a little
                if hs[0].span and hs[1].span and (hs[0].span[0] + hs[0].span[1]) > (hs[1].span[0] + hs[1].span[1]) + 4: add += 3
                if e['up']:
                    free = [h for i, h in enumerate(hs) if h.air > s or (not h.holds and not any(w == i for w in way))]
                    if not free: bad.append('nothing free to go up')
                    else:
                        h = max(free, key=lambda h: h.air)
                        h.air = max(h.air, s + AIR_DOWN)
                # An AIR line from now on: a hand that holds nothing on and strikes nothing now goes up, and stays.
                options = [None]
                for end, land in e['airspan']:
                    holding = lambda sd: any(longs[i].last > t for i in hs[sd].holds)
                    options = [sd for sd in (0, 1) if not holding(sd) and not any(w == sd for w in way)] or [None]
                for sd in options:
                    hh, bb = [h.copy() for h in hs], list(bad)
                    if e['airspan']:
                        end, land = e['airspan'][-1]
                        if sd is None: bb.append('no hand free to go up the AIR line')
                        else: hh[sd].air = max(hh[sd].air, sec(end) - 1e-6)   # down at its end, onto what is there
                    nxt.append((cost + add + 1000 * len(bb), tuple(hh), broken + tuple((t, x) for x in bb), tight + tuple((t, x) for x in tt), (state, t, way, sd)))
        nxt.sort(key=lambda x: x[0])
        seen, states = set(), []
        for st in nxt:
            k = (st[1][0].key(), st[1][1].key())
            if k in seen: continue
            seen.add(k); states.append(st)
            if len(states) >= beam: break
    best = states[0]
    if trace:
        path, st = [], best
        while st[4]: path.append(st); st = st[4][0]
        for st in reversed(path):
            prev, t, way, sd = st[4]
            if not trace[0] <= t / RES <= trace[1]: continue
            hand = lambda h: f"{'up ' if h.air > sec(t) else ''}{'holds ' + str([round(x) for i in h.holds for x in longs[i].at(t)]) if h.holds else ''} at {None if h.span is None else tuple(round(x) for x in h.span)}"
            print(f'  {t / RES:.3f} ' + ' '.join(f"{'LR'[w]}:{round(a)}-{round(b)}{x[2] and ' ' + x[2]}" for x, w in zip(ev[t]['strike'], way) for a, b in [x[:2]])
                  + (f" | up the AIR line: {'LR'[sd]}" if ev[t]['airspan'] and sd is not None else '') + f"  || L {hand(st[1][0])}  R {hand(st[1][1])}")
    return list(best[2]), list(best[3])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('charts', nargs='+'); ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--trace', nargs=2, type=float, metavar=('FROM', 'TO'), help='how the best way plays these measures')
    a = ap.parse_args()
    at = lambda t: f'{t / RES:.3f}'
    for path in a.charts:
        broken, tight = play(load_c2s(path), trace=a.trace)
        print(f'{path}: {len(broken)} not playable, {len(tight)} tight')
        if a.quiet: continue
        for t, what in broken: print(f'  {at(t)} {what}')
        for t, what in tight: print(f'  {at(t)} tight: {what}')


if __name__ == '__main__':
    main()
