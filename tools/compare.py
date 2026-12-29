"""A c2s chart beside the PJSK chart it is made from, and beside the game's own
chart of the song.

  compare.py append.json ours.c2s [official.c2s --offset 2] [--from 85 --to 110] [--flick-taps] [--lifts] [--swipes] [--handoffs]

First every PJSK note nothing in ours is hit for: a key that went missing, or
one changed on purpose (say so in songs/<name>.py). Every long note that ours
does not hold: a hand holds one or two and plays on (docs/charting.md), so it is
seldom right to let go. Notes one after the other that share a key here and
none in PJSK: struck for the one it is good for the other, which makes a hard
sweep easy. And every AIR CRUSH plate where PJSK has nothing at all:
made up, so it goes. Then, with the official
chart, what each measure is made of in both. --offset: official measure minus
PJSK measure. Measures are PJSK's, from 0, which is also what ours count.
"""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from c2s import RES, Long, load_c2s, load_pjsk
from draft import (SLACK, FLK_SECONDS, LINE_SECONDS, RUN_SECONDS, SWEEP_SECONDS, SWEPT_SECONDS,
                   STEP, guided_swipes, hold_restrikes, late_branches, over, path, shared_heads, span,
                   sweep_paths, sweep_relays, tail_traces, trace_pickups)
from settings import early_master


def hit(c):
    """Every (tick, cell, width) of a c2s chart a hand has to be at."""
    out = [(n.tick, n.cell, n.width) for n in c.notes]
    out += [p[:3] for l in c.longs for p in l.points if p[3]]
    out += [p[:3] for l in c.lines for p in l.points if p[4]]
    return out + [p[:3] for z in c.crushes for p in z.plates()]


def missing(p, c, slack=5):
    """[(tick, cell, width, what)] of PJSK notes with nothing of c on them.
    A trace along a long note is the hand that is there already.
    A trace head on the same strip can also start by contact."""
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
        if l.kind == 'GUIDE' or not l.head: continue
        t, x, w, _ = l.points[0]
        if covered(t, x, w): continue
        # Keep a genuine strike and partial overlaps visible. A
        # colour change on a held strip needs no second attack.
        if l.trace_head and any(a.tick < t < a.last and a.at(t) == span(x, w) for a in c.longs): continue
        out.append((t, x, w, 'head of a long note'))
    return sorted(out)


def lost_attacks(p, c):
    """In pre-Trace MASTER every judged long head is a separate strike.
    A step can satisfy missing() but cannot replace that strike."""
    if not early_master(p.name): return
    heads = {}
    for l in c.longs:
        if l.head: heads.setdefault(l.tick, []).append(l.points[0][1:3])
    for l in p.longs:
        if not l.head or l.kind == 'GUIDE' or l.last - l.tick < 2: continue
        x, w = span(*l.points[0][1:3])
        row = heads.get(l.tick, [])
        best = max(row, key=lambda q: min(q[0]+q[1], x+w) - max(q[0], x), default=None)
        if best and over(x, w, *best):
            row.remove(best)
        else:
            yield l.tick, x, w


def merged_chords(p, c):
    """An independent arm of a simultaneous long chord has only
    a step on the finished path. Ignore trace heads, a branch
    sharing an attack and exact handoffs at a source release."""
    rows, ends, starts = {}, {}, {}
    for l in p.longs:
        if l.kind == 'GUIDE': continue
        ends.setdefault(l.last, []).append(span(*l.points[-1][1:3]))
        if l.head and not l.trace_head and l.last-l.tick >= 2:
            rows.setdefault(l.tick, []).append(span(*l.points[0][1:3]))
    for l in c.longs:
        if l.kind != 'GUIDE': starts.setdefault(l.tick, []).append(l.points[0][1:3])
    for t, row in rows.items():
        if len(row) < 2: continue
        for x, w in row:
            if all(over(x, w, *k) for k in row): continue
            if any(over(x, w, *k) for k in starts.get(t, ())): continue
            if any(x <= a+v and a <= x+w for a, v in ends.get(t, ())): continue
            if any(l.tick < t < l.last and over(x, w, *l.at(t)) for l in c.longs):
                yield t, x, w


def covered_pickups(p, c):
    """A real wide attack over an unjudged narrow tip became a step.
    Another hand might take the open side. Keep continuous steps when
    the free hand already plays the accents or the whole strip pulses."""
    tips, steps, heads = {}, set(), {}
    for l in p.longs:
        if not l.end and l.kind != 'GUIDE':
            tips.setdefault(l.last, []).append(span(*l.points[-1][1:3]))
    for l in c.longs:
        if l.kind == 'SLD':
            steps.update(q[:3] for q in l.points[1:-1] if q[3])
    for t, x, w, kind in c.heads():
        if kind in ('TAP', 'CHR', 'HLD', 'SLD'): heads.setdefault(t, []).append((x, w))
    for l in p.longs:
        if l.kind == 'GUIDE' or not l.head or l.trace_head or l.last-l.tick < 2: continue
        t, (x, w) = l.tick, span(*l.points[0][1:3])
        if w < 6 or (t, x, w) not in steps or any(over(x, w, *a) for a in heads.get(t, ())): continue
        for y, v in tips.get(t, ()):
            if x <= y and y+v <= x+w and max(y-x, x+w-y-v) >= 2:
                yield t, x, w, y, v
                break


def relay_taps(p, c):
    """Original taps covered only by a visible step. The path already
    reaches them, but check whether the other hand needs a separate
    strike (SAN値直葬 MASTER m130). A trace is meant to pass held."""
    heads, steps = {}, {}
    for t, x, w, _ in c.heads(): heads.setdefault(t, []).append((x, w))
    for l in c.longs:
        if l.kind != 'SLD': continue
        for t, x, w, shown in l.points[1:-1]:
            if shown: steps.setdefault(t, []).append((x, w))
    for n in p.notes:
        if n.trace or n.tick not in steps: continue
        x, w = span(n.cell, n.width)
        if any(over(x, w, *q) for q in heads.get(n.tick, ())): continue
        if any(over(x, w, *q) for q in steps[n.tick]):
            yield n.tick, x, w


def guide_entries(p, c):
    """Very short guides linking a grounded hit or a held tip to
    a trace head. A separate FLK can already carry that motion."""
    guides = [g for g in p.longs if g.kind == 'GUIDE' and g.tick < g.last
              and p.seconds(g.last)-p.seconds(g.tick) <= SWEEP_SECONDS+1e-9]
    if not guides: return
    contacts = {(l.tick, *span(*l.points[0][1:3])) for l in p.longs if l.trace_head and l.kind != 'GUIDE'}
    heads = contacts & {l.points[0][:3] for l in c.longs}
    starts = {(n.tick, n.cell, n.width) for n in c.notes if n.kind in ('TAP', 'CHR') and not n.air}
    starts.update(l.points[-1][:3] for l in c.longs if not l.air)
    starts.difference_update(l.points[0][:3] for l in c.lines)
    strikes = sorted(n.tick for n in c.notes)
    for g in guides:
        start = g.tick, *span(*g.points[0][1:3])
        end = g.last, *span(*g.points[-1][1:3])
        if start in starts and end in heads and bisect_right(strikes, g.tick) == bisect_right(strikes, g.last):
            yield start, end


def trace_restarts(p, c):
    """Review a trace-headed long that became a new press on held keys.
    Include short gaps in dotted strips. Keep deliberate lifts, separate
    ground swipes and barely touching sides out of this diagnostic."""
    heads = {}
    for l in p.longs:
        if l.kind != 'GUIDE' and l.trace_head:
            heads.setdefault(l.tick, []).append(span(*l.points[0][1:3]))
    if not heads: return
    for l in c.longs:
        t, x, w, _ = l.points[0]
        if (x, w) not in heads.get(t, ()): continue
        for prev in c.longs:
            u, y, v, _ = prev.points[-1]
            if prev.air or not 0 <= t-u <= RES//16: continue
            if min(x+w, y+v) - max(x, y) <= min(w, v)/2: continue
            if c.seconds(t) - c.seconds(u) > .1 + 1e-9: continue
            if any(u <= n.tick <= t and n.kind == 'FLK' and over(x, w, n.cell, n.width)
                   for n in c.notes): continue
            yield t, x, w
            break


def sweep_restarts(p, c, slack=4):
    """Trace sweeps starting on keys just released, for a person to
    review. A genuine tap or a new long note is a separate gesture."""
    ends, traces, starts = {}, {}, {}
    for l in c.longs:
        for t in range(l.last, l.last + slack + 1):
            ends.setdefault(t, []).append(l.points[-1][1:3])
    for n in p.notes:
        (traces if n.trace else starts).setdefault(n.tick, []).append((n.cell, n.width))
    for l in p.longs:
        if l.kind != 'GUIDE': starts.setdefault(l.tick, []).append(l.points[0][1:3])

    def touches(point, rows):
        t, x, w = point[:3]
        return any(min(x + w, y + v) - max(x, y) > 0.3 for y, v in rows.get(t, ()))

    out = []
    for l in c.longs:
        if l.kind != 'SLD' or len(l.points) < 3: continue
        head = l.points[0]
        if not touches(head, ends) or touches(head, starts): continue
        # A fitted arc can have extra control points between the traces.
        if touches(head, traces) and touches(l.points[-1], traces) and any(
                touches(q, traces) for q in l.points[1:-1]):
            out.append(head[:3])
    return out


def sweep_landings(p, c):
    """A converted swipe releases onto the next long note's head
    within a swipe step. Review by hand, including real re-strikes."""
    traces, starts = {}, {}
    for n in p.notes:
        if n.trace: traces.setdefault(n.tick, []).append(span(n.cell, n.width))
    for g in p.longs:
        if g.kind != 'GUIDE': starts.setdefault(g.tick, []).append(g.points[0][1:3])

    def touches(point, rows):
        t, x, w = point[:3]
        return any(over(x, w, a, b) for a, b in rows.get(t, ()))

    out = []
    for l in c.longs:
        if l.kind != 'SLD' or len(l.points) < 3 or touches(l.points[0], starts): continue
        if not touches(l.points[-1], traces) or not any(touches(q, traces) for q in l.points[1:-1]): continue
        t, x, w = l.points[-1][:3]
        if any(h.tick >= t and c.seconds(h.tick) - c.seconds(t) <= SWEEP_SECONDS + 1e-9
               and over(x, w, *h.points[0][1:3]) for h in c.longs):
            out.append((t, x, w))
    return out


def source_flicks(p):
    for n in p.notes:
        if n.flick: yield n.tick, *span(n.cell, n.width), n.flick, n.trace
    for l in p.longs:
        if l.kind != 'GUIDE' and l.flick:
            yield l.last, *span(*l.points[-1][1:3]), l.flick, False


def guide_jumps(p, c):
    """A slide follows both ends of a guide, but misses a sharp
    change of position or width. Allow two ticks to make the jump
    on either side of the beat. Check separately drawn effects."""
    at = {}
    for i, l in enumerate(c.longs):
        if l.kind == 'SLD':
            for q in l.points:
                if q[3]: at.setdefault(q[:3], set()).add(i)

    def distance(a, b): return max(abs(a[0]-b[0]), abs(sum(a)-sum(b)))

    def reached(l, q):
        return any(distance(l.at(t), q[1:3]) < .8 for t in range(q[0]-STEP, q[0]+STEP+1))

    for g in p.longs:
        if g.kind != 'GUIDE' or g.last-g.tick < 2*STEP: continue
        if not any(b[0]-a[0] <= STEP and distance(a[1:3], b[1:3]) >= 1
                   for a, b in zip(g.points, g.points[1:])): continue
        keys = lambda q: (q[0], *span(*q[1:3]))
        arms = at.get(keys(g.points[0]), set()) & at.get(keys(g.points[-1]), set())
        if len(arms) != 1: continue
        arm = c.longs[next(iter(arms))]
        pts = path(g)
        for a, b in zip(pts, pts[1:]):
            if b[0]-a[0] > STEP or distance(a[1:3], b[1:3]) < 1: continue
            if not reached(arm, a) or not reached(arm, b):
                yield a[0], g.tick, g.last
                break


def guide_steps(p, c):
    """A plain trace just before the last turn of a guide may be
    counted twice, as a FLK and as the strip it already follows."""
    guides = {(g.tick, g.last) for g in p.longs if g.kind == 'GUIDE'}
    if not guides: return
    dots = {(n.tick, *span(n.cell, n.width)) for n in p.notes if n.trace and not n.flick}
    strokes = [n for n in c.notes if n.kind == 'FLK' and not n.air and (n.tick, n.cell, n.width) in dots]
    for l in c.longs:
        if l.kind != 'SLD' or (l.tick, l.last) not in guides: continue
        for f in strokes:
            if not l.tick < f.tick < l.last or c.seconds(l.last)-c.seconds(f.tick) > SWEEP_SECONDS: continue
            x, w = l.at(f.tick)
            if min(x+w, f.cell+f.width) - max(x, f.cell) >= .75*f.width:
                yield f, l


def guided_ups(p, c):
    """An UP trace at the end of a guide was written as a rub.
    Check whether the incoming hand can follow the guide and lift.
    A short outgoing sweep may be a better fit on the floor."""
    ups, strokes = {}, {}
    for n in p.notes:
        if n.trace and n.flick == 'U': ups.setdefault(n.tick, []).append(span(n.cell, n.width))
    if not ups: return
    lifts = {l.points[0][:3] for l in c.lines}
    for n in c.notes:
        if n.kind == 'FLK' and not n.air and n.tick in ups and (n.tick, n.cell, n.width) not in lifts:
            strokes.setdefault(n.tick, []).append(n)
    for g in p.longs:
        if g.kind != 'GUIDE' or p.seconds(g.last)-p.seconds(g.tick) <= SWEEP_SECONDS: continue
        x, w = span(*g.points[-1][1:3])
        for t in range(g.last-SLACK, g.last+SLACK+1):
            for f in strokes.get(t, ()):
                if any(over(x, w, a, v) and over(a, v, f.cell, f.width) for a, v in ups[t]):
                    yield g, f


def up_rubs(p, c):
    """A run of FLKs on common keys from repeated upward flicks.
    See whether the hand can stay up. An intervening tap or a long
    note may need it on the floor throughout."""
    ups = {(t, x, w) for t, x, w, way, trace in source_flicks(p) if trace and way == 'U'}
    if not ups: return
    strokes = sorted((n for n in c.notes if n.kind == 'FLK'), key=lambda n: n.tick)
    counts = Counter(n.tick for n in strokes)
    runs = []
    run = []
    for n in strokes:
        if n.air or counts[n.tick] > 1 or (n.tick, n.cell, n.width) not in ups:
            run = []
            continue
        if (not run or c.seconds(n.tick) - c.seconds(run[-1].tick) > .2
                or not over(n.cell, n.width, left, right-left)):
            run = []
            runs.append(run)
            left, right = n.cell, n.cell + n.width
        left, right = max(left, n.cell), min(right, n.cell + n.width)
        run.append(n)
    for run in runs:
        if len(run) >= 4 and c.seconds(run[-1].tick) - c.seconds(run[0].tick) >= LINE_SECONDS:
            yield run[0].tick, run[-1].tick, len(run)


def unlifted_lines(p, c):
    """Ground pickups without a source flick. AHD continuations
    and drawn turns are not new pickups. Check repeated ups that
    begin just after a strike by hand."""
    flicks = {}
    for t, x, w, _, _ in source_flicks(p):
        flicks.setdefault(t, []).append((x, w))
    for l in c.lines:
        if l.target not in ('TAP', 'CHR', 'FLK', 'HLD', 'SLD'): continue
        t, x, w = l.points[0][:3]
        if not any(over(x, w, a, v) for u in range(t-SLACK, t+SLACK+1)
                   for a, v in flicks.get(u, ())):
            yield t, x, w


def missing_lifts(p, c):
    """Ordinary flicks, flicked releases and trace flicks on converted
    tails without a corresponding lift. Check an upward trace even
    when the unjudged tip became a step. Review the hand, never auto-add."""
    lifts = [(n.tick, n.cell, n.width) for n in c.notes if n.air or n.kind == 'AIR']
    tips = [l.points[-1][:3] for l in c.longs]
    steps, ends = {}, {}
    for l in c.longs:
        if l.kind != 'SLD': continue
        for t, x, w, visible in l.points[1:-1]:
            if visible: steps.setdefault(t, []).append((x, w))
    for l in p.longs:
        if not l.end and l.kind != 'GUIDE' and l.last in steps:
            ends.setdefault(l.last, []).append(span(*l.points[-1][1:3]))
    lifts.extend(l.points[-1][:3] for l in c.longs if l.air)
    lifts.extend(l.points[0][:3] for l in c.lines)
    lifts.sort()
    tips.sort()

    def touches(rows, t, x, w):
        i = bisect_left(rows, (t - SLACK,))
        while i < len(rows) and rows[i][0] <= t + SLACK:
            if over(x, w, *rows[i][1:]): return True
            i += 1
        return False

    for t, x, w, direction, trace in sorted(source_flicks(p)):
        if trace and not touches(tips, t, x, w):
            if direction != 'U' or not any(a <= x and x+w <= a+v for a, v in ends.get(t, ())): continue
            if not any(over(x, w, *k) for k in steps[t]): continue
        if not touches(lifts, t, x, w): yield t, x, w, direction


def opposed_swipes(p, c):
    """A plain trace may have acquired an outward arrow against
    its guide. Use the arriving segment at a turn and skip an
    ambiguous crossing. Two hands can still trade the swipe."""
    guides = [g for g in p.longs if g.kind == 'GUIDE']
    if not guides: return
    traces = {(n.tick, *span(n.cell, n.width)) for n in p.notes if n.trace and n.flick in ('', 'U')}
    for f in c.notes:
        if f.kind != 'FLK' or f.air or (f.tick, f.cell, f.width) not in traces: continue
        directions = set()
        for g in guides:
            if not g.tick < f.tick <= g.last: continue
            x, w = g.at(f.tick)
            if abs(x + w/2 - f.cell - f.width/2) > 1: continue
            prev = max(q[0] for q in g.points if q[0] < f.tick)
            y, v = g.at(max(prev, f.tick-24))
            shift = x + w/2 - y - v/2
            if abs(shift) >= 1 - 1e-9: directions.add('R' if shift > 0 else 'L')
        if len(directions) == 1 and f.flick not in directions:
            yield f, directions.pop()


def swipe_turns(p, c):
    """Arrows against a run of three or more moving traces. Keep
    the incoming direction on the turn itself. A repeated position,
    a jump or two simultaneous swipes can start a different gesture.
    A drawn guide has its own check in opposed_swipes()."""
    dots = {(n.tick, *span(n.cell, n.width)): n.flick for n in p.notes if n.trace and n.flick in ('', 'U')}
    if not dots: return
    guides = [l for l in p.longs if l.kind == 'GUIDE']
    strokes = sorted((n for n in c.notes if n.kind == 'FLK'), key=lambda n: n.tick)
    counts = Counter(f.tick for f in strokes)
    mid = lambda f: f.cell + f.width / 2
    dot = lambda f: dots.get((f.tick, f.cell, f.width))
    tips = {}
    for l in c.longs:
        t, x, w, _ = l.points[0]
        if l.ex and (t, x, w) in dots: tips.setdefault(t, []).append(x+w/2)

    def guided(f):
        # A wide trace can straddle the end of one guide and the
        # beginning of the next (99 Glooms MASTER m14.75).
        for g in guides:
            if not g.tick <= f.tick <= g.last: continue
            x, w = g.at(f.tick)
            # Fast rows of upward traces can travel inside a
            # single wide background (ULTIM@TE☆BE∀M!! m105).
            if dot(f) == 'U' and w >= 3*f.width: continue
            if min(x+w, f.cell+f.width) - max(x, f.cell) >= min(w, f.width)/2: return True
        return False

    runs = []
    run = []
    for f in strokes:
        if f.air or counts[f.tick] > 1 or dot(f) is None:
            run = []
            continue
        if (not run or dot(f) != dot(run[-1]) or c.seconds(f.tick) - c.seconds(run[-1].tick) > RUN_SECONDS
                or not .5 <= abs(mid(f) - mid(run[-1])) <= 6):
            run = []
            runs.append(run)
        run.append(f)
    for run in runs:
        if len(run) < 2: continue
        ways = ['R' if mid(a) < mid(b) else 'L' for a, b in zip(run, run[1:])]
        if len(run) == 2:
            # A gold hold can be the last trace of a quick sweep.
            a, b = run
            t = b.tick + (b.tick-a.tick)
            if b.tick-a.tick > 12 or counts[t] or len(tips.get(t, ())) != 1: continue
            dx = tips[t][0] - mid(b)
            if not .5 <= abs(dx) <= 5 or dx*(mid(b)-mid(a)) <= 0: continue
            ways.append(ways[0])
        for i, f in enumerate(run):
            j = max(0, i-1)
            if f.flick == ways[j]: continue
            continues = j > 0 and ways[j-1] == ways[j] or j+1 < len(ways) and ways[j+1] == ways[j]
            if continues and not guided(f): yield f, ways[j]


def swipe_pauses(p, c):
    """Two strokes connected by a stationary guide. A hand may
    be able to hold the outer edge until the return stroke."""
    flicks = {(n.tick, n.cell, n.width) for n in c.notes if n.kind == 'FLK' and not n.air}
    if not flicks: return
    dots = {(n.tick, *span(n.cell, n.width)) for n in p.notes if n.trace and not n.flick}
    for g in p.longs:
        if g.kind != 'GUIDE' or len(g.points) < 4 or g.last-g.tick < 8: continue
        pts = path(g)
        for a, b, d, e in zip(pts, pts[1:], pts[2:], pts[3:]):
            if b[1:3] != d[1:3] or a[1:3] == b[1:3] or d[1:3] == e[1:3]: continue
            if not all(q[:3] in dots and q[:3] in flicks for q in (a, b, d, e)): continue
            if (c.seconds(d[0])-c.seconds(b[0]) >= RUN_SECONDS
                    and max(c.seconds(b[0])-c.seconds(a[0]), c.seconds(e[0])-c.seconds(d[0])) < FLK_SECONDS):
                yield b[0], d[0], b[1], b[2]


def narrow_swipes(p, c):
    """A two-lane critical trace can shrink to a red two-key hit
    in the middle of a swipe. Check either end of a run too. A
    real tap or an AIR line landing can be a separate attack."""
    dots = {(n.tick, *span(n.cell, n.width)) for n in p.notes
            if n.trace and n.crit and not n.flick and abs(n.width - 8/3) < .01}
    if not dots: return
    taps = {}
    for n in p.notes:
        if not n.trace: taps.setdefault(n.tick, []).append(span(n.cell, n.width))
    anchors = {q[:3] for l in c.lines for q in (l.points[0], l.points[-1])}
    flicks = sorted((n for n in c.notes if n.kind == 'FLK'), key=lambda n: n.tick)
    times = [c.seconds(n.tick) for n in flicks]
    for n in c.notes:
        if n.kind not in ('TAP', 'CHR') or n.width != 2 or n.air: continue
        key = n.tick, n.cell, n.width
        if key not in dots or key in anchors: continue
        if any(over(n.cell, n.width, x, w) for x, w in taps.get(n.tick, ())): continue
        t = c.seconds(n.tick)
        for i in range(bisect_right(times, t-RUN_SECONDS), bisect_left(times, t+RUN_SECONDS)):
            f = flicks[i]
            if f.tick != n.tick and abs(f.cell + f.width/2 - n.cell - n.width/2) <= 5:
                yield n
                break


def flick_taps(p, c):
    """Pairs to inspect by hand. A FLK can run into a later TAP on
    the same keys. In short steps along a guide, rubbing to trigger
    each FLK can also catch a neighbouring TAP (メモリア m60)."""
    flicks = sorted((n for n in c.notes if n.kind == 'FLK'), key=lambda n: n.tick)
    if not flicks: return
    times = [c.seconds(n.tick) for n in flicks]
    traces = {}
    for n in p.notes:
        if n.trace and not n.flick:
            traces.setdefault(n.tick, []).append(span(n.cell, n.width))
    slow = set()
    for g in p.longs:
        if g.kind != 'GUIDE': continue
        prev = None
        for i in range(bisect_right(times, c.seconds(g.tick)), bisect_right(times, c.seconds(g.last))):
            n = flicks[i]
            if not over(n.cell, n.width, *g.at(n.tick)): continue
            if not any(over(n.cell, n.width, x, w) for x, w in traces.get(n.tick, ())): continue
            if prev is not None:
                dt = times[i] - times[prev]
                a = flicks[prev]
                dx = abs(n.cell + n.width / 2 - a.cell - a.width / 2)
                # A three-key step in a 205 BPM 16th is about 41 keys/s.
                # Leave quick single sweeps out of the adjacent-key search.
                if FLK_SECONDS <= dt <= SWEPT_SECONDS and dx <= 3 and dx <= 42 * dt:
                    slow.update((prev, i))
            prev = i
    for tap in c.notes:
        if tap.kind != 'TAP': continue
        t = c.seconds(tap.tick)
        for i in range(bisect_left(times, t - SWEPT_SECONDS - 1e-9), bisect_right(times, t)):
            n = flicks[i]
            overlap = min(n.cell + n.width, tap.cell + tap.width) - max(n.cell, tap.cell)
            if (overlap > 0 and n.tick < tap.tick) or (i in slow and overlap >= -1):
                yield n, tap


def long_trace_rubs(p, c):
    """Flag sustained rubbing made from traces with no flick of their
    own. A short pause or an accent can fall inside a continuous run.
    A person still has to distinguish held paths from separate swipes."""
    traces, attacks = {}, {}
    for n in p.notes:
        group = traces if n.trace and not n.flick else attacks
        group.setdefault(n.tick, []).append(span(n.cell, n.width))
    runs = []
    for n in sorted(c.notes, key=lambda n: n.tick):
        if n.kind != 'FLK' or (n.cell, n.width) in attacks.get(n.tick, ()): continue
        if not any(over(n.cell, n.width, x, w) for x, w in traces.get(n.tick, ())): continue
        if not runs or c.seconds(n.tick) - c.seconds(runs[-1][-1]) > .2 + 1e-9:
            runs.append([])
        runs[-1].append(n.tick)
    return [(run[0], run[-1], len(run)) for run in runs
            if len(set(run)) >= 10 and c.seconds(run[-1]) - c.seconds(run[0]) >= 1.2 - 1e-9]


def scrub_slides(p, c):
    """A wide back-and-forth rub hand-written over the very same
    traces that the draft turned into a SLIDE (0668 APPEND m75).
    Actual held strips under independent swipes must stay."""
    rub = [n for n in c.notes if n.kind == 'FLK' and n.width >= 8]
    if len(rub) < 3: return []
    out = []
    traces = [n for n in p.notes if n.trace and not n.flick]
    for l in c.longs:
        if l.kind != 'SLD': continue
        t, x, w, _ = l.points[0]
        hits = [n for n in rub if t < n.tick < l.last]
        if len({n.tick for n in hits}) < 3: continue
        if not (any(n.cell == 0 for n in hits) and any(n.cell + n.width == 16 for n in hits)): continue
        if any(g.kind != 'GUIDE' and g.tick <= t < g.last and over(x, w, *g.at(t)) for g in p.longs): continue
        steps = {n.tick for n in traces if t < n.tick <= l.last and over(*span(n.cell, n.width), *l.at(n.tick))}
        if len(steps) >= 4 and max(steps) - min(steps) >= (l.last - t) / 2:
            out.append((t, x, w))
    return out


def repeated_sweeps(p, c):
    """A hand-drawn SLIDE and a draft SLIDE may follow the same row
    of traces. Distinct branches sharing only a start are fine."""
    groups = {}
    for l in c.longs:
        if l.kind == 'SLD' and len(l.points) >= 4:
            groups.setdefault(l.points[0][:3], []).append(l)
    out = []
    for (t, x, w), group in groups.items():
        if len(group) < 2: continue
        for i, l in enumerate(group):
            for other in group[:i]:
                last = min(l.last, other.last)
                if last - t < .8 * (max(l.last, other.last) - t): continue
                if any(g.kind != 'GUIDE' and g.tick == t and g.last >= last and
                       over(x, w, *g.points[0][1:3]) for g in p.longs): continue
                # Use the original samples. Fitted and hand-drawn curves
                # need not keep the same number of hidden points.
                shared = set()
                for n in p.notes:
                    if not n.trace or not t < n.tick < last: continue
                    mid = n.cell + n.width / 2
                    if all(abs(a + v / 2 - mid) <= 1.5 for a, v in (l.at(n.tick), other.at(n.tick))):
                        shared.add(n.tick)
                if len(shared) >= 3 and max(shared) - min(shared) >= (last - t) / 2:
                    out.append((t, x, w))
    return sorted(set(out))


def let_go(p, c):
    """[(long note of PJSK's, how much of it ours holds or has an AIR line for)]
    of those of 0.3 s and more that are held for less than 4/5."""
    out, hands = [], c.longs + [Long('SLD', [(*q[:3], True) for q in l.points]) for l in c.lines]
    for l in p.longs:
        if l.kind == 'GUIDE' or p.seconds(l.last) - p.seconds(l.tick) < 0.3: continue
        ticks = [l.tick + (l.last - l.tick) * (i + .5) / 24 for i in range(24)]
        held = sum(any(x.points[0][0] <= t <= x.points[-1][0] and min(sum(l.at(t)), sum(x.at(t))) - max(l.at(t)[0], x.at(t)[0]) > 0.3 for x in hands) for t in ticks) / 24
        if held < 0.8: out.append((l, held))
    return out


def forgiven(p, c, seconds=0.15):
    """[(tick, tick, keys, keys)] of notes this close, one after the other, that
    share a key in c and share none in PJSK. Traces are not struck there."""
    at, common = {}, lambda a, b: min(a[1], b[1]) - max(a[0], b[0])
    for t, cell, w, _ in c.heads(): at.setdefault(t, []).append((cell, cell + w))
    # At a joined head the only new press may be the tap alongside
    # the step (0107 MASTER m35.75). Rounding can put a third of
    # that tap inside the original head. Do not count it twice.
    steps = {(t, x, w) for l in c.longs for t, x, w, v in l.points[1:-1] if v}
    real = [(n.tick, n.cell, n.cell + n.width) for n in p.notes if not n.trace]
    for l in p.longs:
        if l.kind == 'GUIDE' or not l.head: continue
        t, x, w, _ = l.points[0]
        a, v = span(x, w)
        if (t, a, v) in steps and not any(common(o, (a, a + v)) > 0 for o in at.get(t, ())): continue
        real.append((t, x, x + w))
    real.sort()
    ours = [max((o for o in at.get(t, ()) if common(o, (a, b)) > 0.3), key=lambda o: common(o, (a, b)), default=None) for t, a, b in real]
    out = []
    for i, x in enumerate(real):
        for k in range(i + 1, len(real)):
            y = real[k]
            if p.seconds(y[0]) - p.seconds(x[0]) > seconds: break
            if y[0] > x[0] and ours[i] and ours[k] and common(x[1:], y[1:]) < 0.1 < common(ours[i], ours[k]): out.append((x[0], y[0], ours[i], ours[k]))
    return out


def made_up(p, c, slack=5):
    """The ticks of plates that stand for nothing in PJSK's chart: no note, and
    no long note that ends on a flick."""
    real = [n.tick for n in p.notes] + [l.last for l in p.longs if l.flick]
    return sorted({u for z in c.crushes for u, *_ in z.plates() if not any(abs(t - u) <= slack for t in real)})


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
    for z in c.crushes:
        if not z.interval: add(z.tick, 'trail')
        for t, *_ in z.plates(): add(t, 'plate')
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('source'); ap.add_argument('ours'); ap.add_argument('official', nargs='?')
    ap.add_argument('--offset', type=int, default=0)
    ap.add_argument('--lifts', action='store_true', help='review missing lifts and AIR lines without a source flick')
    ap.add_argument('--handoffs', action='store_true', help='review wide heads, re-strikes and short guides into trace heads')
    ap.add_argument('--swipes', action='store_true', help='review FLK directions on guides and trace runs, and narrow traces in swipes')
    ap.add_argument('--flick-taps', action='store_true', help='also list FLKs near ordinary TAPs for manual review')
    ap.add_argument('--from', dest='first', type=int, default=0); ap.add_argument('--to', type=int, default=9999)
    a = ap.parse_args()
    source, ours = load_pjsk(a.source), load_c2s(a.ours)
    inside = lambda m: a.first <= m < a.to
    gone = [m for m in missing(source, ours) if inside(m[0] / RES)]
    print(len(gone), 'PJSK notes nothing is hit for')
    for t, cell, w, what in gone: print(f'  {t / RES:8.3f}  keys {cell:.0f}-{cell + w - 1:.0f}  {what}')
    for t, x, w in lost_attacks(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  original MASTER long note lost its head')
    for t, x, w in merged_chords(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  chord head has only a SLIDE step')
    for t, x, w in relay_taps(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  original tap has only a SLIDE step')
    for n, arms in shared_heads(source, ours):
        if inside(n.tick / RES): print(f'  {n.tick / RES:8.4f}  {n.kind} {n.cell}+{n.width} duplicates the head of {len(arms)} unjudged arm(s)')
    for t, start, stop in guide_jumps(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.4f}  check jump on guide {start / RES:.4f}-{stop / RES:.4f} against SLIDE or drawing')
    if a.handoffs:
        for (t, x, w), (u, y, v) in guide_entries(source, ours):
            if inside(t / RES):
                print(f'  {t / RES:8.4f}  guide from {x}+{w} into trace head {y}+{v} after {u-t} ticks')
        for _, h, _ in hold_restrikes(source, ours):
            t, x, w, _ = h.points[0]
            if inside(t / RES): print(f'  {t / RES:8.4f}  HOLD {x}+{w} starts on a stationary SLIDE tip')
        for t, x, w, y, v in covered_pickups(source, ours):
            if inside(t / RES): print(f'  {t / RES:8.4f}  head {x}+{w} over tip {y}+{v} became a step: check for a hand change')
    if a.lifts:
        for t, x, w, direction in missing_lifts(source, ours):
            if inside(t / RES): print(f'  {t / RES:8.4f}  keys {x}-{x+w-1}  flick {direction} without lift')
        for g, f in guided_ups(source, ours):
            if inside(f.tick / RES): print(f'  {f.tick / RES:8.4f}  FLK {f.cell}+{f.width} on an up trace from guide at {g.tick / RES:.4f}')
        for t, x, w in unlifted_lines(source, ours):
            if inside(t / RES): print(f'  {t / RES:8.4f}  keys {x}-{x+w-1}  AIR line without a source flick')
    if a.swipes:
        for f, l in guide_steps(source, ours):
            if inside(f.tick / RES): print(f'  {f.tick / RES:8.4f}  FLK on guided SLIDE ending at {l.last / RES:.4f}')
        for (t, x, w), n, way in guided_swipes(source, ours):
            if inside(t / RES):
                what = n.kind if n else 'no separate stroke'
                print(f'  {t / RES:8.4f}  {what} at {x}+{w} after a short guide {way}')
        for t, end, count in up_rubs(source, ours):
            if inside(t / RES): print(f'  {t / RES:8.4f}-{end / RES:.4f}  {count} FLKs from repeated upward traces')
        for f, way in opposed_swipes(source, ours):
            if inside(f.tick / RES): print(f'  {f.tick / RES:8.4f}  FLK {f.cell}+{f.width} {f.flick} against guide {way}')
        for f, way in swipe_turns(source, ours):
            if inside(f.tick / RES): print(f'  {f.tick / RES:8.4f}  FLK {f.cell}+{f.width} {f.flick} against trace run {way}')
        for t, u, x, w in swipe_pauses(source, ours):
            if inside(t / RES): print(f'  {t / RES:8.4f}-{u / RES:.4f}  stationary guide {x}+{w} between two brushes')
        for n in narrow_swipes(source, ours):
            if inside(n.tick / RES): print(f'  {n.tick / RES:8.4f}  {n.kind} {n.cell}+{n.width} from a narrow trace beside a FLK')
    if a.flick_taps:
        for f, tap in flick_taps(source, ours):
            if not inside(tap.tick / RES): continue
            dt = ours.seconds(tap.tick) - ours.seconds(f.tick)
            print(f'  {tap.tick / RES:8.4f}  TAP {tap.cell}+{tap.width} near FLK {f.cell}+{f.width} '
                  f'{f.flick} at {f.tick / RES:.4f} ({dt * 1000:.0f} ms)')
    for l in late_branches(source, ours):
        t, x, w, _ = l.points[0]
        if inside(t / RES): print(f'  {t / RES:8.4f}  keys {x}-{x + w - 1}  headless branch starts one tick late')
    for l in trace_pickups(source, ours):
        t, x, w, _ = l.points[0]
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  trace starts a plain long note')
    for t, x, w in trace_restarts(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  trace head after a long note: check for a held path')
    for t, x, w in sweep_restarts(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  trace sweep starts on a long note tail')
    for t, x, w in sweep_landings(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  trace sweep ends just before a long note head')
    for t, x, w in repeated_sweeps(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  two SLIDEs follow the same traces')
    for t, x, w in scrub_slides(source, ours):
        if inside(t / RES): print(f'  {t / RES:8.3f}  keys {x}-{x + w - 1}  check for a trace SLIDE under a wide flick run')
    for t, u, count in long_trace_rubs(source, ours):
        if t < a.to * RES and u >= a.first * RES:
            print(f'  {t / RES:8.3f}-{u / RES:.3f}  {count} FLKs from traces over {ours.seconds(u) - ours.seconds(t):.2f}s: check for a held path')
    for n, _ in tail_traces(source, ours):
        if inside(n.tick / RES): print(f'  {n.tick / RES:8.3f}  keys {n.cell}-{n.cell + n.width - 1}  trace duplicates a long note tail as {n.kind}')
    for l, _ in sweep_paths(source, ours):
        if inside(l.tick / RES): print(f'  {l.tick / RES:8.3f}  SLIDE follows rounded trace edges')
    for l, _ in sweep_relays(source, ours):
        if inside(l.tick / RES): print(f'  {l.tick / RES:8.3f}  merged traces have no visible SLIDE step')
    loose = [(l, held) for l, held in let_go(source, ours) if inside(l.tick / RES)]
    print(len(loose), 'PJSK long notes ours lets go of')
    for l, held in loose: print(f'  {l.tick / RES:8.3f}-{l.last / RES:.3f}  keys {l.points[0][1]:.0f}-{sum(l.points[0][1:3]) - 1:.0f}  held {held:.0%}')
    free = [x for x in forgiven(source, ours) if inside(x[0] / RES)]
    print(len(free), 'times two notes share a key that share none in PJSK')
    for t, u, x, y in free: print(f'  {t / RES:8.3f}  keys {x[0]}-{x[1] - 1}, then {u / RES:.3f}  keys {y[0]}-{y[1] - 1}')
    extra = [t for t in made_up(source, ours) if inside(t // RES)]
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
