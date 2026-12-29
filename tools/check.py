"""Looks over a hand-written c2s: what a player cannot do, and slips.

  check.py chart.c2s ...

Counts, then one line a finding: notes on top of each other, a note under a
long note's body, more than two hands, a note under the hand that holds an AIR
line, a leap no hand makes, an AIR line too short to lift for, and AIR CRUSH
with no hand free; an AIR, or a fast run of keys, while both hands hold; TAPs
that creep along (the hand slides there); plates and ACTIONs where the scroll
stops or leaps, plates and ACTIONs that hide the floor, a FLK on the end of a long
note; an AIR line or AIR CRUSH in the air that arrives while the scroll is fast
(it rushes into the face). A finding is a place to look at, not always a fault (real charts have
each of them somewhere).
"""
from bisect import bisect_left, bisect_right
import sys
from c2s import RES, Crush, load_c2s
from settings import early_master

HAND = 11           # keys one hand covers (official charts ask for that much)
HALF = 8            # keys a hand plays with its fingers while some of them hold: half the field
RUN, RUN_SECONDS = 8, 0.09   # so many keys, closer than that, are a run for the fingers of hands that hold
AIR_SECONDS = 0.2
HIDE_SECONDS = 0.25  # an airborne bar can hide the next strike on these keys
LEAP = ((0.075, 4), (0.12, 7), (0.17, 10))   # seconds, keys a hand moves


def hands(spans):
    """The fewest hands that cover these (left, right) spans."""
    count, reach = 0, -1
    for left, right in sorted(spans):
        if right <= reach: continue
        count += 1
        reach = max(left + HAND, right)   # one wide note is one hand's
    return count


def fingers(note, held):
    """Whether a hand that holds a long note has this one under its other
    fingers: a key and a half of it clear of what is held, in its half."""
    a, b = note
    for x, y in held:
        left, right = max(a, y - HALF), min(b, x + HALF)
        if right - left - sum(max(0, min(right, v) - max(left, u)) for u, v in held) >= 1.5: return True
    return False


def pinned(chart, t):
    """The two narrow long notes that keep a hand each down at t, where they
    start, or on; None if a hand is free to lift. Two in one hand's reach are
    one hand's, and over a broad one the game does write AIRs."""
    S = chart.seconds
    held = sorted((l.at(max(t, l.tick))[0], sum(l.at(max(t, l.tick)))) for l in chart.longs if l.tick <= t < l.last and S(l.last) - S(t) > 0.15)
    if not held or any(b - a > 6 for a, b in held): return None
    return (held[0], held[-1]) if held[-1][1] - held[0][0] > HAND else None


def scrolled(chart):
    """How far the scroll has gone at a time, both in seconds."""
    parts = [(chart.seconds(t), chart.seconds(t + d), v) for t, d, v in chart.sfl]
    return lambda s: s + sum((min(s, b) - a) * (v - 1) for a, b, v in parts if a < s)


def air_obstructions(chart):
    """(line or ALD, point index, bar, ground contact) for each obstruction.
    AHD and ASD draw a pink ACTION bar even without a single ALD (0709
    APPEND m73). Check the bar's own keys, including on bends and fans."""
    heads = {}
    for t, x, w, kind in chart.heads():
        if kind != 'AIR': heads.setdefault(t, []).append((x, w, kind))
    ticks = sorted(heads)

    def below(t, x, w):
        def overlaps(y, v): return min(x+w, y+v) - max(x, y) > 1e-6
        i = bisect_left(ticks, t)
        while i < len(ticks) and chart.seconds(ticks[i]) - chart.seconds(t) < HIDE_SECONDS - 1e-9:
            u = ticks[i]
            for y, v, kind in heads[u]:
                if overlaps(y, v): return u, y, v, kind
            i += 1
        for l in chart.longs:
            if l.kind != 'GUIDE' and l.tick < t <= l.last:
                y, v = l.at(t)
                if overlaps(y, v): return t, y, v, l.kind + ' path'

    for line in chart.lines:
        for i, (t, x, w, _, action) in enumerate(line.points):
            if action and (hit := below(t, x, w)):
                yield line, i, (t, x, w), hit
    for z in chart.crushes:
        for i, (t, x, w, _) in enumerate(z.plates()):
            if hit := below(t, x, w):
                yield z, i, (t, x, w), hit


def slide_links(chart):
    """SLIDE releases that read like steps into another SLIDE. The short
    window includes offset tips. At a larger gap look for the same keys,
    including gaps that the scroll compresses to a few frames."""
    direct = early_master(chart.name)
    slides = [l for l in chart.longs if l.kind == 'SLD']
    ends = sorted(slides, key=lambda l: l.last)
    times = [chart.seconds(l.last) for l in ends]
    way = scrolled(chart)
    for b in slides:
        t, x, w, _ = b.points[0]
        start = chart.seconds(t)
        for a in ends[bisect_left(times, start - .2):bisect_right(times, start)]:
            u, y, v, _ = a.points[-1]
            # Early MASTER has distinct ground attacks on either side
            # of a rest (magic number m29/37). Keep the rest intact.
            if direct and t != u: continue
            overlap = min(x + w, y + v) - max(x, y)
            if overlap <= 0: continue
            stop = chart.seconds(u)
            same = 2 * overlap >= min(w, v)
            # A lifted hand flicking out past a different start is a
            # separate motion (Hibana APPEND 46-51). Keep both hands.
            if a.air and (x, w) != (y, v) and any(n.kind == 'FLK' and u <= n.tick <= t
                    and n.cell < max(x + w, y + v) and n.cell + n.width > min(x, y) for n in chart.notes):
                continue
            if same and min(start - stop, abs(way(start) - way(stop))) <= .1 + 1e-9:
                yield a, b
            elif not a.air and start - stop <= .06 + 1e-9:
                yield a, b


def moving_part(points, direction):
    """From a tip into a moving SLIDE. Stop at the first step, turn,
    pause, width-only move or near-instant jump on either edge."""
    end = 0
    for i, (a, b) in enumerate(zip(points, points[1:]), 1):
        _, x, w, _ = a
        _, y, v, visible = b
        if abs(b[0] - a[0]) <= 3 or min(direction*(y-x), direction*(y+v-x-w)) <= 0: break
        end = i
        if visible: break
    x, w = points[0][1:3]
    y, v = points[end][1:3]
    return end if min(abs(x-y), abs(x+w-y-v)) >= w/2 else 0


def diagonal_links(chart):
    """Two diagonals meet at a corner, with no shared key. Only
    continue if both edges run in the same direction. A stationary
    strip, a fan or a lift is a different gesture."""
    # These charts have no trace handoffs. Neighbouring keys are
    # separate attacks even when the two diagonals point the same way.
    if early_master(chart.name): return
    starts = {}
    for b in chart.longs:
        if b.kind == 'SLD': starts.setdefault(b.tick, []).append(b)
    anchors = {l.points[0][:3] for l in chart.lines}
    landings = {}
    strikes = {(n.tick, n.cell, n.width) for n in chart.notes if n.kind in ('TAP', 'CHR')}
    for l in chart.lines:
        t, x, w = l.points[-1][:3]
        # A tap beside the handoff can already be the landing
        # (一千光年 MASTER m71). It leaves the strip continuous.
        if (t, x, w) in strikes: continue
        landings.setdefault(t, []).append((x, w))
    for a in chart.longs:
        if a.kind != 'SLD' or a.air or a.points[-1][:3] in anchors: continue
        t, x, w, _ = a.points[-1]
        for b in starts.get(t, ()):
            if b.points[0][:3] in anchors: continue
            _, y, v, _ = b.points[0]
            if min(x+w, y+v) != max(x, y): continue
            # The hand coming down from an AIR line gets its own
            # head, even when the other hand arrives alongside it.
            if any(min(y+v, p+q) - max(y, p) >= min(v, q)/2 for p, q in landings.get(t, ())): continue
            # A staggered pair with a common lifted release starts
            # on two hands, one of which is still finishing a stroke.
            if b.air and any(l.air and t < l.tick < l.last == b.last for l in chart.longs): continue
            d = 1 if x < y else -1
            i = moving_part(a.points[::-1], -d)
            j = moving_part(b.points, d)
            if not i or not j: continue
            # The new step reaches into both strips. Round towards
            # the incoming side so a new strike can stay beside it.
            width = min(2*min(w, v), max(2, (w+v)//2))
            key = max(x, y) - ((width+1)//2 if x < y else width//2)
            if any(n.tick == t and n.cell < key+width and n.cell+n.width > key for n in chart.notes): continue
            if any(l is not a and l is not b and l.tick <= t <= l.last and
                   l.at(t)[0] < max(x+w, y+v) and sum(l.at(t)) > min(x, y) for l in chart.longs): continue
            yield a, b, a.points[-1-i][0], b.points[j][0], key, width


def overlapping_tips(chart):
    """A pickup at the edge can arrive just before the release it
    belongs to (0647 MASTER 130-131). Review the two paths by hand."""
    starts = {}
    for l in chart.longs:
        if l.kind == 'SLD': starts.setdefault(l.tick, []).append(l)
    for a in chart.longs:
        if a.kind != 'SLD': continue
        u, x, w, _ = a.points[-1]
        for t in range(u - 4, u):
            for b in starts.get(t, ()):
                y, v = b.points[0][1:3]
                if a.tick < t and u < b.last and min(x + w, y + v) > max(x, y):
                    yield a, b


STAIR_ON_SLIDE = 'narrow TAP stairs follow the same SLIDE'
HOLD_ON_SLIDE = 'HOLD repeats a stationary part of a SLIDE'
RAPID_LIFT = 'AIR followed by three rapid taps within its span'


def doubled(chart):
    """Possible leftovers of a sweep already rewritten by hand."""
    paths = set()
    for l in chart.longs:
        path = l.kind, tuple(l.points)
        if path in paths: yield l.tick, f'duplicate {l.kind} path on the same keys'
        paths.add(path)
    taps = sorted((n for n in chart.notes if n.kind in ('TAP', 'CHR')), key=lambda n: n.tick)
    holds = [l for l in chart.longs if l.kind == 'HLD']
    for slide in chart.longs:
        if slide.kind != 'SLD': continue
        for h in holds:
            if not slide.tick < h.tick < h.last <= slide.last: continue
            span = h.points[0][1:3]
            if slide.at(h.tick) == slide.at(h.last) == span and all(
                    p[1:3] == span for p in slide.points if h.tick < p[0] < h.last):
                yield h.tick, HOLD_ON_SLIDE
        on = []
        for n in taps:
            if not slide.tick < n.tick < slide.last: continue
            x, w = slide.at(n.tick)
            if min(x + w, n.cell + n.width) - max(x, n.cell) >= 1 and abs(x + w / 2 - n.cell - n.width / 2) <= 1.2:
                on.append(n)
        for a, b, c in zip(on, on[1:], on[2:]):
            if not a.tick < b.tick < c.tick or max(a.width, b.width, c.width) > 3: continue
            if abs(a.cell - c.cell) < 3: continue
            s, t, u = map(chart.seconds, (a.tick, b.tick, c.tick))
            if max(t - s, u - t) < .06:
                yield slide.tick, STAIR_ON_SLIDE
                break


def rapid_lifts(chart):
    """A single AIR followed by three fast single taps within its span."""
    rows = {}
    for n in chart.notes:
        if n.kind in ('TAP', 'CHR'): rows.setdefault(n.tick, []).append(n)
    ticks = sorted(rows)
    for i, t in enumerate(ticks[:-3]):
        if len(rows[t]) != 1 or not rows[t][0].air: continue
        first = rows[t][0]
        run = ticks[i:i + 4]
        if any(len(rows[u]) != 1 for u in run): continue
        if any(chart.seconds(b) - chart.seconds(a) >= .085 for a, b in zip(run, run[1:])): continue
        if all(first.cell <= rows[u][0].cell and rows[u][0].cell + rows[u][0].width <= first.cell + first.width for u in run):
            yield t


def symmetric_turns(chart):
    """One centre flick between two mirrored pairs. Two hands
    moving in opposite directions on the same row can leave their
    combined centre still (混沌ブギ APPEND m74)."""
    rows = {}
    for n in chart.notes:
        if n.kind == 'FLK': rows.setdefault(n.tick, []).append(n)

    def pair(row):
        if len(row) != 2: return False
        a, b = sorted(row, key=lambda n: n.cell)
        return a.width == b.width and a.cell + a.width <= 8 and a.cell + b.cell + b.width == 16

    ticks = sorted(rows)
    for a, t, b in zip(ticks, ticks[1:], ticks[2:]):
        if len(rows[t]) != 1 or not pair(rows[a]) or not pair(rows[b]): continue
        f = rows[t][0]
        if 2*f.cell + f.width == 16 and chart.seconds(b) - chart.seconds(a) < .2:
            yield t


def check(chart):
    found = []
    at = lambda t: f'{t // RES}:{t % RES:03d}'
    S = chart.seconds
    def say(t, text): found.append((t, f'{at(t)} {text}'))
    for t, what in doubled(chart): say(t, what)
    for l in chart.longs:
        for t, x, w, _ in l.points:
            left, width = round(x, 3), round(w, 3)
            if not (left >= 0 and width > 0 and left + width <= 16 + 1e-6):
                say(t, f'{l.kind} point outside the slider at {left:g}+{width:g}')
    for t in rapid_lifts(chart): say(t, RAPID_LIFT)
    for t in symmetric_turns(chart): say(t, 'central FLK between mirrored pairs may read no motion')
    for a, b in slide_links(chart):
        say(b.tick, f'SLIDE starts on a SLIDE tail after {S(b.tick) - S(a.last):.3f}s')
    for a, b, *_ in diagonal_links(chart):
        say(b.tick, 'two SLIDEs meet edge to edge on a diagonal')
    for a, b in overlapping_tips(chart):
        say(b.tick, f'SLIDE starts {a.last - b.tick} ticks before an overlapping SLIDE tail')
    for n in chart.notes:
        if n.kind == 'AIR' and any(l.kind == 'SLD' and l.tick < n.tick < l.last and
                                   any(q[:3] == (n.tick, n.cell, n.width) for q in l.points) for l in chart.longs):
            say(n.tick, 'AIR left on a SLIDE step without its release')
    heads = {}
    for n in chart.notes:
        if n.kind != 'AIR': heads.setdefault(n.tick, []).append((n.cell, n.cell + n.width, n.kind))
    for l in chart.longs: heads.setdefault(l.tick, []).append((l.points[0][1], sum(l.points[0][1:3]), l.kind))
    ends = {}
    for l in chart.longs: ends.setdefault(l.last, []).append((l.points[-1][1], sum(l.points[-1][1:3])))
    for t, row in heads.items():
        row.sort()
        for a, b in zip(row, row[1:]):
            if min(a[1], b[1]) > max(a[0], b[0]) and not ({a[2], b[2]} & {'HLD', 'SLD'}): say(t, f'{a[2]} {a[0]}-{a[1]} over {b[2]} {b[0]}-{b[1]}')
    for line in chart.lines:
        # AHD can continue a previous AIR line. Ground starts, however,
        # must still match after a CHR change or a SLIDE splice.
        t, x, w = line.points[0][:3]
        if line.target in ('HLD', 'SLD'):
            attached = any(l.kind == line.target and l.points[-1][:3] == (t, x, w)
                           for l in chart.longs)
        elif line.target in ('TAP', 'CHR', 'FLK'):
            attached = (x, x+w, line.target) in heads.get(t, ())
        else:
            attached = True
        if not attached: say(t, f'AIR line has no matching {line.target} at {x}-{x+w}')
        # Check the interval since the last gesture, ignoring hidden
        # bends. A long ASD can still end in a burst of actions.
        previous = t
        for q in line.points[1:]:
            if not q[4]: continue
            gap = S(q[0]) - S(previous)
            if gap < AIR_SECONDS - 1e-9:
                say(previous, f'AIR line of {gap:.3f}s between actions')
            previous = q[0]
    up = [(l.points[0][0], l.points[-1][0], l.points[0][1], sum(l.points[0][1:3])) for l in chart.lines]
    moved = {n.tick + k for n in chart.notes if n.air for k in range(-2, 8)} | {l.last + k for l in chart.longs if l.air for k in range(-2, 8)}
    moved |= {q[0] + k for l in chart.lines for q in l.points if q[4] for k in range(-2, 8)}
    cuts = {p[0] for z in chart.crushes for p in z.plates()}
    for t in sorted(set(heads) | cuts):
        row = [(a, b) for a, b, _ in heads.get(t, [])]
        held = []
        for l in chart.longs:
            if l.tick < t < l.last:
                cell, w = l.at(t); held.append((cell, cell + w))
                for a, b, kind in heads.get(t, []):
                    if kind != 'FLK' and min(b, cell + w) - max(a, cell) > 0.5: say(t, f'note {a}-{b} on a long note at {cell:.1f}-{cell + w:.1f}')
        # Lines off one note, or off one hand's notes, are one hand.
        rising = {s for s in {(a, max(0, c // 8)) for a, b, c, d in up if a < t < b}}
        # A plate where a hand goes up or down an AIR anyway is cut by that.
        need = hands([n for n in row if not fingers(n, held)] + held) + len(rising) + (1 if t in cuts and not rising and t not in moved else 0)
        if need > 2: say(t, f'{need} hands: notes {row} held {[(round(a, 1), round(b, 1)) for a, b in held]} lines {len(rising)} plate {t in cuts}')
    # A hand that holds plays on with its other fingers. A long fast run is too
    # much where it goes to keys that do not lie against what is held.
    run, off = [], 0
    for t in sorted(heads):
        held = []
        for a, b in sorted((l.at(t)[0], sum(l.at(t))) for l in chart.longs if l.tick + 4 < t < l.last - 4):
            if held and a < held[-1][1] + 0.1: held[-1] = (held[-1][0], max(b, held[-1][1]))
            else: held.append((a, b))
        both = len(held) >= 2 and held[-1][1] - held[0][0] > HALF
        free = [(a, b) for a, b, _ in heads[t] if not any(x - 0.6 <= a and b <= y + 0.6 for x, y in held)]
        if both and len(held) >= 3 and free: say(t, f'{len(held)} long notes apart are held and {free} struck')
        if run and (not both or S(t) - S(run[-1]) > RUN_SECONDS):
            if len(run) >= RUN and off * 4 >= len(run): say(run[0], f'a run of {len(run)} keys while both hands hold, {off} of them away from what is held')
            run, off = [], 0
        if both and free:
            run.append(t); off += any(all(a > y + 1.1 or b < x - 1.1 for x, y in held) for a, b in free)
    if len(run) >= RUN and off * 4 >= len(run): say(run[0], f'a run of {len(run)} keys while both hands hold, {off} of them away from what is held')
    # Narrow TAPs a key or two on from each other, closer than a hand taps. (Under
    # 0.05 s apart they are a sweep over the whole field, which the game has.)
    narrow, seen = sorted((n for n in chart.notes if n.kind in ('TAP', 'CHR') and n.width <= 2), key=lambda n: n.tick), set()
    for n in narrow:
        if id(n) in seen: continue
        creep = [n]
        while True:
            b = next((q for q in narrow if 0.05 < S(q.tick) - S(creep[-1].tick) < 0.11 and abs(q.cell - creep[-1].cell) <= 3), None)
            if not b: break
            creep.append(b)
        moved_by = sum(abs(q.cell - p.cell) for p, q in zip(creep, creep[1:]))
        if len(creep) >= 5 and len(creep) - 1 <= moved_by <= 2.4 * (len(creep) - 1): say(n.tick, f'{len(creep)} narrow TAPs creep along: a SLIDE?'); seen |= {id(q) for q in creep}
    for t in sorted({n.tick for n in chart.notes if n.air} | {l.last for l in chart.longs if l.air}):
        down = pinned(chart, t)
        if down: say(t, f'AIR while both hands are held down at {down[0][0]:.0f}-{down[0][1]:.0f} and {down[1][0]:.0f}-{down[1][1]:.0f}')
    # TAP stairs under a line ask for both hands (2 % of the official lines have any).
    for a, b, c, d in up:
        ts = [t for t in sorted(heads) if a < t < b and any(x[2] != 'FLK' for x in heads[t])]
        if any(S(q) - S(p) < 0.085 and S(r) - S(q) < 0.085 for p, q, r in zip(ts, ts[1:], ts[2:])): say(a, 'TAP stairs under an AIR line')
    # Green trails look like AIR.
    for z in chart.crushes:
        if not z.interval and z.color == 'GRN': say(z.tick, 'a green trail')
    # Plates on one trail are a tick to 1/16 apart; on the beats each stands alone.
    for z in chart.crushes:
        if 48 <= z.interval <= z.duration: say(z.tick, f'plates {z.interval} ticks apart on one trail: write them one by one')
    # What is done in the air is timed by seeing it come: not while the scroll
    # stands still or leaps, nor hanging there because it stops right after.
    way = scrolled(chart)
    def comes(t):
        s = S(t); return 0.6 < (way(s) - way(s - 0.4)) / 0.4 < 1.6 and (way(s + 0.2) - way(s)) / 0.2 > 0.4
    for obj, _, (t, x, w), (u, y, v, kind) in air_obstructions(chart):
        bar = 'AIR CRUSH' if isinstance(obj, Crush) else 'AIR ACTION'
        say(t, f'{bar} {x:g}-{x+w:g} hides {kind} {y:g}-{y+v:g} at {at(u)}')
    for t in sorted(cuts):
        if not comes(t): say(t, 'a plate where the scroll stops, slows or leaps')
    for l in chart.lines:
        for q in l.points:
            if q[4] and heads and q[0] < max(heads) and not comes(q[0]): say(q[0], "an AIR line's ACTION where the scroll stops, slows or leaps")
    for z in chart.crushes:
        after = [t for t in heads if t > z.tick + z.duration]
        if 0 < z.interval < 38400 and z.width >= 8 and after and S(min(after)) - S(z.tick + z.duration) < HIDE_SECONDS: say(z.tick, 'a stack of plates before the keys that follow: they cannot be seen')
    # A held hand cannot supply a new press on exactly the same keys.
    # Check the source for a trace or a genuine re-strike. A FLK needs a rub.
    for n in chart.notes:
        if n.kind in ('TAP', 'CHR') and (n.cell, n.cell + n.width) in ends.get(n.tick, ()):
            say(n.tick, f'{n.kind} {n.cell}-{n.cell + n.width} on the end of a long note')
        if n.kind != 'FLK': continue
        # A centre flick can lie across two different releases. Check
        # their union on this beat only. Later strokes can be independent.
        tails = ends.get(n.tick, ())
        covered = tails and all(any(a <= x < b for a, b in tails) for x in range(n.cell, n.cell + n.width))
        if covered or any(-4 <= n.tick - l.last <= 10 and l.points[-1][1:3] == (n.cell, n.width) for l in chart.longs):
            say(n.tick, f'FLK {n.cell}-{n.cell + n.width} on the end of a long note')
    # One hand alone under a line: how far it has to leap.
    for a, b, c, d in up:
        rows = [(t, min(x[0] for x in heads[t]), max(x[1] for x in heads[t])) for t in sorted(heads) if a < t < b]
        for p, q in zip(rows, rows[1:]):
            gap = max(q[1] - p[2], p[1] - q[2], 0)
            for seconds, keys in LEAP:
                if S(q[0]) - S(p[0]) < seconds and gap > keys: say(q[0], f'one hand leaps {gap} keys in {S(q[0]) - S(p[0]):.3f}s under an AIR line'); break
    from draft import centred_pulses, flick_heads, rushed, slide_pickups
    for l, _, _ in centred_pulses(chart):
        say(l.tick, 'rounding moves the SLIDE centre across a plain strike')
    for l, f in flick_heads(chart):
        say(l.tick, f'plain {l.kind} head on a FLK path after {S(l.tick) - S(f.tick):.3f}s')
    for n, cell, gap in slide_pickups(chart):
        say(n.tick, f'SLIDE enters key {cell} {gap:.3f}s before a plain {n.kind}')
    for t, what in rushed(chart): say(t, f'{what} ends in the air while the scroll is fast: it rushes into the face')
    return sorted(set(found))


if __name__ == '__main__':
    for path in sys.argv[1:]:
        c = load_c2s(path)
        n = lambda k: sum(x.kind == k for x in c.notes)
        count = sum(1 for z in c.crushes for _ in z.plates())
        airs = sum(bool(x.air) for x in c.notes) + sum(bool(l.air) for l in c.longs)
        print(f'{path}: TAP {n("TAP")} CHR {n("CHR")} FLK {n("FLK")} HLD {sum(l.kind == "HLD" for l in c.longs)} SLD {sum(l.kind == "SLD" for l in c.longs)} AIR {airs} lines {len(c.lines)} plates {count}')
        for _, text in check(c): print('  ' + text)
