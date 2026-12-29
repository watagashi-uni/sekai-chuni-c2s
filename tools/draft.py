"""A first c2s of a PJSK chart, to write the 中二 chart from.

  draft.py in.json out.c2s [--music ID] [--creator NAME] [--level L] [--hxd]

in.json is what sus_to_json makes of the .sus. It applies the note-for-note
rules of docs/charting.md. Read it next to the original (render.py),
edit the song script (edit.py), rebuild it and run check.py.
"""
import argparse
from bisect import bisect_left, bisect_right
from copy import deepcopy
from itertools import groupby
from math import ceil, floor
from c2s import RES, Chart, Crush, Line, Long, Note, load_pjsk, save_c2s
from check import air_obstructions, diagonal_links, pinned, slide_links

SLACK = 4            # ticks: PJSK puts a trace or a guide a moment off its note
APART = 6            # ticks before a real re-strike after a release (Edit.restrike)
STEP = 2             # ticks a long note takes to jump aside
CURVE = 0.03         # keys a curve in straight pieces may be off
RUN_SECONDS = 0.09   # traces closer than this are one swipe: FLK, never CHR
RUN_STEP = 0.04      # traces along a guide closer than this are a sweep of the floor, not a lift
FLK_SECONDS = 0.035  # and no closer than this
LINE_SECONDS = 0.23  # shorter, and no hand is lifted
SWEPT_SECONDS = 0.12 # a press this much ahead of a note counts as it (ATTACK from 5 frames), and a little
NEXT_SECONDS = 0.15  # notes this close: where they share no key in PJSK, they share none here
THIN = 0.1           # seconds: a stroke no longer than this that is wide goes across
AIR_GAP = 0.25       # seconds between two AIRs of one hand
HELD_SECONDS = 0.1   # traces on the same keys this soon after a note: the finger stays down
NEAR_TICKS = 12      # a long note that leaps is under a trace that falls where it is this close by
SWEEP_SECONDS = 0.06 # FLKs this close one after another, 4 or more, that move along: one SLIDE
RUSH = 2.0           # scroll this fast as something in the air arrives: it rushes into the face
RUSH_TICKS = 24      # over the ticks just before it arrives
AIRS = {'U': 'AIR', 'L': 'AUL', 'R': 'AUR'}


def edge(x):
    """A PJSK lane edge as a key edge: the nearest one, mirrored about the middle. Every
    3 lanes are 4 keys; the 13 edges of the 12 lanes are 0 1 3 4 5 7 8 9 11 12 13 15 16."""
    return int(x + 0.5) if x < 8 else 16 - int(16 - x + 0.5)


def span(cell, width):
    """The keys of a PJSK note: each of its edges at the nearest key edge (edge()). So what lies
    side by side in PJSK does here, and what does not overlap does not; what is mirrored stays
    mirrored, a note in the middle stays there, and none moves by more than 1/3 key. A note of
    2 lanes is 2 or 3 keys, by where it lies; of 4 lanes 5 or 6. A note of one lane is 2 keys
    (one is too small to strike), as near its place as it goes."""
    if width > 1.5:
        a, b = edge(cell), edge(cell + width)
        return min(a, 15), max(1, b - a)
    w = 2
    left = cell + (width - w) / 2
    lean = -0.001 if cell + width / 2 < 8 else 0.001   # a tie goes outwards
    return max(0, min(16 - w, int(left + lean + 0.5))), w


def tiles(notes):
    """Keys for the notes of a stair whose steps lie side by side: {id: (cell, width)}.
    Rounded by their edges, so that they still do: six of 2 lanes over the field
    are 3 2 3 3 2 3, as the game's charts write them. Each rounded on its own
    would be 3 wide and lean on the next, now by one key and now by none."""
    out = {}
    rows = {}
    for n in notes:
        if n.width >= 2: rows.setdefault(n.tick, []).append(n)
    ticks = sorted(rows)
    beside = lambda a, b, way: abs(b.width - a.width) < 0.1 and abs(b.cell - a.cell - way * a.width) < 0.1
    for way in (1, -1):
        for i, t in enumerate(ticks):
            for n in rows[t]:
                run = [n]
                for u in ticks[i + 1:]:
                    gap = u - run[-1].tick
                    if gap > 48 or len(run) > 1 and gap > run[1].tick - run[0].tick + 1: break
                    b = next((x for x in rows[u] if beside(run[-1], x, way)), None)
                    if b and (len(run) < 2 or abs(gap - run[1].tick + run[0].tick) <= 1): run.append(b)
                if len(run) < 3: continue
                for x in run:
                    left, right = edge(x.cell), edge(x.cell + x.width)
                    out[id(x)] = (left, right - left)
    return out


def apart(p, longs, keys):
    """keys, {id: (cell, width)}, so that notes one after the other that share no
    key in PJSK share none here. A shared key forgives: struck for the one, it
    is good for the other, and a hard sweep is none any more. span() makes them
    lean on each other by a key now and then. First a note moves over by one,
    where that is not enough it gets narrower; what lies in one place keeps to
    one place as long as it goes on. Returns the keys of notes and of HOLDs."""
    out = dict(keys)
    still = lambda l: all(q[1:3] == l.points[0][1:3] for q in l.points)
    events = sorted([(n.tick, n.cell, n.width, n, None) for n in p.notes if not n.trace] + [(l.tick, *l.points[0][1:3], l, l) for l in longs if l.head], key=lambda x: x[0])
    parts = []
    for x in events:
        if not parts or p.seconds(x[0]) - p.seconds(parts[-1][-1][0]) > NEXT_SECONDS: parts.append([])
        parts[-1].append(x)
    for part in parts:
        group = lambda x: ('long', id(x[3])) if x[4] else (round(x[1], 2), round(x[2], 2))
        home, now, fixed, rules = {}, {}, set(), {}
        for x in part:
            g = group(x)
            home[g] = x[1:3]
            now.setdefault(g, out.get(id(x[3])) or span(*x[1:3]))
            if x[4] and not still(x[4]): fixed.add(g)
        def rule(g, h): rules.setdefault(g, set()).add(h); rules.setdefault(h, set()).add(g)
        for i, x in enumerate(part):
            for y in part[i + 1:]:
                if p.seconds(y[0]) - p.seconds(x[0]) > NEXT_SECONDS: break
                if min(x[1] + x[2], y[1] + y[2]) - max(x[1], y[1]) < 0.1: rule(group(x), group(y))
            for l in longs:   # and what is struck beside a long note that is held
                if not l.tick < x[0] < l.last or l is x[3] or not still(l): continue
                cell, w = l.points[0][1:3]
                if min(x[1] + x[2], cell + w) - max(x[1], cell) >= 0.1: continue
                g = ('long', id(l))
                if g not in now: now[g] = out.get(id(l)) or span(cell, w); home[g] = (cell, w); fixed.add(g)
                rule(group(x), g)
        touch = lambda a, b: min(a[0] + a[1], b[0] + b[1]) > max(a[0], b[0])
        def ways(g):
            if g in fixed: return [now[g]]
            (cell, width), w = home[g], span(*home[g])[1]
            return [(c, v) for v in ([w, w - 1] if w > 2 else [w]) for c in range(0, 17 - v) if abs(c + v / 2 - cell - width / 2) <= 1]
        def cost(g, way): return abs(way[0] + way[1] / 2 - home[g][0] - home[g][1] / 2) + 1.1 * (span(*home[g])[1] - way[1])
        def price(new):
            at = lambda g: new.get(g, now[g])
            return sum(cost(g, w) - cost(g, now[g]) for g, w in new.items()) + 50 * sum(touch(at(g), at(h)) / (2 if h in new else 1) for g in new for h in rules[g])
        for _ in range(200):
            bad = next(((g, h) for g in rules for h in rules[g] if touch(now[g], now[h]) and (g, h) not in fixed), None)
            if not bad: break
            g, h = bad
            before = price({g: now[g], h: now[h]})
            best = min(({g: a, h: b} for a in ways(g) for b in ways(h)), key=lambda new: (round(price(new), 6), sorted(new.values())))
            if price(best) >= before - 1e-6: fixed.add((g, h)); fixed.add((h, g)); continue   # no room
            now.update(best)
        for x in part: out[id(x[3])] = now[group(x)]
    return out


def over(a, w, b, v): return min(a + w, b + v) - max(a, b) > 0.3


def stairs(notes, longs):
    """The traces of a stair: notes that go across the field one way at an even
    pace, four or more with at most the ends struck (TAP, FLICK), over a long
    note that the other hand holds. They are keys of their own, where they lie
    on the long note too; not steps of it."""
    traces = [n for n in notes if n.trace and not n.flick]
    rest = sorted(traces, key=lambda n: n.tick)
    def on(n):
        for l in longs:
            if not l.tick - SLACK <= n.tick <= l.last + SLACK: continue
            cell, w = l.at(min(max(n.tick, l.tick), l.last))
            if min(n.cell + n.width, cell + w) - max(n.cell, cell) >= 0.6 * min(n.width, w): return True
        return False
    step = lambda a, b: 8 < b.tick - a.tick <= 24 and abs(b.width - a.width) < 0.1 and 1 < abs(b.cell - a.cell) <= 1.5 * a.width
    out = []
    while rest:
        run = [rest.pop(0)]
        after = lambda n: len(run) < 2 or (abs(n.tick - 2 * run[-1].tick + run[-2].tick) <= 1 and (n.cell - run[-1].cell) * (run[-1].cell - run[-2].cell) > 0)
        while True:
            b = next((n for n in rest if step(run[-1], n) and after(n)), None)
            if not b: break
            run.append(b); rest = [n for n in rest if n is not b]
        if len(run) < 2: continue
        way, beat = run[1].cell - run[0].cell, run[1].tick - run[0].tick
        struck = [n for n in notes if not n.trace]
        first = next((n for n in struck if step(n, run[0]) and abs(run[0].tick - n.tick - beat) <= 1 and (run[0].cell - n.cell) * way > 0), None)
        last = next((n for n in struck if step(run[-1], n) and abs(n.tick - run[-1].tick - beat) <= 1 and (n.cell - run[-1].cell) * way > 0), None)
        whole = [n for n in [first, *run, last] if n]
        lying = [on(n) for n in whole]
        if len(whole) >= 4 and any(lying) and lying.count(False) >= 2: out += run
    return out


def untangle(chart, stair=()):
    """Two notes struck together that rounding made overlap: the wider gives way."""
    ticks = {}
    for n in chart.notes: ticks.setdefault(n.tick, []).append(n)
    for row in ticks.values():
        row.sort(key=lambda n: n.cell)
        for a, b in zip(row, row[1:]):
            both = a.cell + a.width - b.cell
            if both <= 0: continue
            if a.width >= b.width: a.width = max(1, a.width - both)
            else: b.cell, b.width = b.cell + both, max(1, b.width - both)
    # And a note beside a long note, over it by the key that rounding gave.
    for n in chart.notes:
        for l in chart.longs:
            if not l.tick < n.tick < l.last or n.width < 3 or n.kind == 'FLK' or any(n is s for s in stair): continue
            cell, w = l.at(n.tick)
            both = min(n.cell + n.width, cell + w) - max(n.cell, cell)
            if not 0.3 < both <= 1.4 or n.cell >= cell and n.cell + n.width <= cell + w: continue
            if n.cell + n.width / 2 > cell + w / 2: n.cell += 1
            n.width -= 1


def sweeps(c, narrow=()):
    """Draft a SLIDE for a moving run of FLKs (4 or more, each within
    SWEEP_SECONDS of the last). Keep each trace as a hidden point so a
    song can restore a one-motion swipe before finish() fits the edges.
    Include the TAP it starts from if there is one. A rub to and fro (a
    turn at nearly every step) over most of the field or in one place stays:
    that is the play. One that jitters on its way across goes."""
    mid = lambda n: n.cell + n.width / 2
    # A two-lane critical trace rounds to either two or three keys. The
    # narrow ones are TAPs in isolation, but belong to the same moving run.
    runs = []
    for n in sorted((n for n in c.notes if n.kind == 'FLK' or id(n) in narrow), key=lambda n: (n.tick, n.cell)):
        open_ = [r for r in runs if r[-1].tick < n.tick and c.seconds(n.tick) - c.seconds(r[-1].tick) <= SWEEP_SECONDS and abs(mid(n) - mid(r[-1])) <= 6]
        if open_: min(open_, key=lambda r: abs(mid(n) - mid(r[-1]))).append(n)
        else: runs.append([n])
    for run in runs:
        if len(run) < 4 or len({(n.cell, n.width) for n in run}) < 2: continue
        if not any(n.kind == 'FLK' for n in run): continue
        steps = [mid(b) - mid(a) for a, b in zip(run, run[1:]) if mid(b) != mid(a)]
        turns = sum(x * y < 0 for x, y in zip(steps, steps[1:]))
        half = len(run) // 2
        drift = abs(sum(map(mid, run[half:])) / (len(run) - half) - sum(map(mid, run[:half])) / half)   # of the two halves
        if turns >= 0.6 * max(1, len(steps) - 1) and (sum(n.width for n in run) / len(run) >= 8 or drift <= 2): continue
        first = run[0]
        # A head with an up-flick of its own starts the slide all the same, if it is
        # struck alone: the hand cannot go up and be on the floor again so soon, the
        # flick is the sweep. Struck with others, it may be the other hand's.
        alone = lambda n: not n.air or sum(m.tick == n.tick and m.kind != 'AIR' for m in c.notes) == 1
        head = max((n for n in c.notes if n.kind in ('TAP', 'CHR') and id(n) not in narrow and alone(n) and 0 < c.seconds(first.tick) - c.seconds(n.tick) <= SWEEP_SECONDS
                    and min(n.cell + n.width, first.cell + first.width) - max(n.cell, first.cell) > -1),
                   key=lambda n: min(n.cell + n.width, first.cell + first.width) - max(n.cell, first.cell), default=None)
        notes = ([head] if head else []) + run
        c.notes = [n for n in c.notes if not any(n is x for x in notes)]
        # The hand goes up off the slide's end: with the last trace's flick, or else the head's
        # (one fling: the flick of the TAP and the traces that spread from it).
        c.longs.append(Long('SLD', [(n.tick, n.cell, n.width, i in (0, len(notes) - 1)) for i, n in enumerate(notes)],
                            air=run[-1].air or (head.air if head else '')))


def joined(longs):
    """Long notes as the hand plays them. PJSK cuts one in two to change its
    colour or shape on the way: a piece nobody judges the end of, the next
    going on from there with no head. In c2s each would have a head to hit, so
    they are one again, with a node where they meet."""
    heads = sorted((l for l in longs if not l.head), key=lambda l: l.tick)
    used = set()
    out = []
    for l in sorted(longs, key=lambda l: l.tick):
        if id(l) in used: continue
        while not l.end:
            a = l.points[-1]
            # The way to the end may be cut narrower just before it (a notch
            # for the mark drawn there): it is as wide as it was.
            for k in range(len(l.points) - 1, 0, -1):
                p, q = l.points[k - 1], l.points[k]
                if a[0] - q[0] > 12: break
                if p[0] == q[0] and p[2] > q[2] + 0.1:
                    a = (a[0], p[1], p[2], a[3]); notch = k; break
            else: notch = None
            if a is l.points[-1]: notch = None
            fit = lambda m: min(m.points[0][1] + m.points[0][2], a[1] + a[2]) - max(m.points[0][1], a[1])
            near = [m for m in heads if id(m) not in used and m is not l and abs(m.tick - l.last) <= 1 and m.last > l.last
                    and fit(m) > 0.6 * max(a[2], m.points[0][2]) and m.last - m.tick > 8 and l.last - l.tick > 8]
            if not near: break
            m = max(near, key=fit)
            used.add(id(m))
            pts = list(l.points[:notch - 1] if notch else l.points[:-1])
            ease = (list(l.ease) + [0] * len(l.points))[:len(pts)]
            l = Long('SLD', pts + [(m.tick, *m.points[0][1:3], True)] + list(m.points[1:]), ex=l.ex, head=l.head, end=m.end, flick=m.flick,
                     trace_head=l.trace_head, ease=ease + (list(m.ease) + [0] * len(m.points))[:len(m.points)])
        out.append(l)
    return out


def marks(longs):
    """(long notes to play, marks drawn on them). A long note with neither head
    nor end that lies on those to play is a drawing: PJSK has nothing else to
    draw with. Left in c2s it would be a third hand."""
    deco = [l for l in longs if not l.head and not l.end]
    play = [l for l in longs if l.head or l.end]
    def on(l):
        inside = 0
        for k in range(5):
            t = l.tick + (l.last - l.tick) * k / 4
            a, w = l.at(t)
            under = [m.at(min(max(t, m.tick), m.last)) for m in play if m.tick - SLACK <= t <= m.last + SLACK and m.last - m.tick > l.last - l.tick]
            inside += sum(max(0, min(a + w, b + v) - max(a, b)) for b, v in under) >= 0.8 * w
        return inside >= 4
    drawn = [l for l in deco if on(l)]
    return [l for l in longs if not any(l is d for d in drawn)], drawn


def late_branches(p, c):
    """A headless arm of a fan can start one tick after its
    siblings. Share their attack without moving the bends or ends.
    Keep actual strikes and hand-edited key ranges separate."""
    silent, played = set(), set()
    for l in p.longs:
        if l.kind == 'GUIDE': continue
        key = (l.tick, *span(*l.points[0][1:3]))
        (played if l.head else silent).add(key)
    if not silent: return
    played.update((n.tick, *span(n.cell, n.width)) for n in p.notes if not n.trace)
    starts = {l.points[0][:3] for l in c.longs}
    ends = {l.points[-1][:3] for l in c.longs if l.kind == 'SLD'}
    for l in c.longs:
        t, x, w, _ = l.points[0]
        if (t, x, w) not in silent or (t, x, w) in played: continue
        head = t-1, x, w
        # A preceding tip there would splice one branch on readback.
        if head in starts and head in played and head not in ends: yield l


def shared_heads(p, c):
    """One tap supplies the attack for one or more headless arms.
    Require an exact strike and both edges in both charts. Only
    the unjudged arm may have been pulled back by a tick. A genuine
    long head, side hit or separate lift needs its own support."""
    silent, taps, real = {}, set(), set()
    for l in p.longs:
        if l.kind == 'GUIDE': continue
        key = l.tick, *span(*l.points[0][1:3])
        if not l.head:
            if l.last-l.tick >= STEP: silent[key] = silent.get(key, 0) + 1
        elif not l.trace_head and l.last-l.tick < STEP:
            if not l.flick: taps.add(key)
        else:
            real.add(key)
    if not silent: return
    taps.update((n.tick, *span(n.cell, n.width)) for n in p.notes if not n.trace)
    # Never borrow an arm from another attack a tick later.
    played = real | taps
    taps.difference_update(real)
    taps.difference_update(l.points[0][:3] for l in c.lines)
    arms = {}
    for l in c.longs:
        key = l.points[0][:3]
        if key in taps: arms.setdefault(key, []).append(l)
    for n in c.notes:
        if n.kind not in ('TAP', 'CHR') or n.air: continue
        key = n.tick, n.cell, n.width
        if key not in arms: continue
        # A headless arm may already be aligned by draft() or late_branches().
        late = n.tick+1, n.cell, n.width
        count = silent.get(key, 0)
        if late not in played: count += silent.get(late, 0)
        if len(arms[key]) <= count: yield n, arms[key]


def guided_swipes(p, c):
    """A critical trace at the far end of a very short guide is
    the swipe off the key or tip. Require both edges to move and
    both ends to match. Check missing endpoints by hand."""
    guides = [g for g in p.longs if g.kind == 'GUIDE' and len(g.points) == 2 and
              g.tick < g.last and c.seconds(g.last) - c.seconds(g.tick) <= SWEEP_SECONDS + 1e-9]
    if not guides: return
    dots = {(n.tick, *span(n.cell, n.width)) for n in p.notes if n.trace and n.crit and not n.flick}
    taps, source = {}, set()
    for n in p.notes:
        if n.trace: continue
        keys = span(n.cell, n.width)
        taps.setdefault(n.tick, []).append(keys)
        if not n.flick: source.add((n.tick, *keys))
    source.update((l.last, *span(*l.points[-1][1:3])) for l in p.longs if l.kind != 'GUIDE' and not l.flick)
    ground = {(n.tick, n.cell, n.width): n for n in c.notes if n.kind in ('TAP', 'CHR') and not n.air}
    starts = ground.keys() | {l.points[-1][:3] for l in c.longs if not l.air}
    anchors = {q[:3] for l in c.lines for q in (l.points[0], l.points[-1])}
    rows = {}
    for n in c.notes: rows.setdefault(n.tick, []).append((n.cell, n.width))
    ways = {}
    for g in guides:
        key = g.tick, *span(*g.points[0][1:3])
        tip = g.last, *span(*g.points[-1][1:3])
        if key not in source or key not in starts or tip not in dots or key in anchors or tip in anchors: continue
        _, x, w = key
        t, y, v = tip
        if (y-x)*(y+v-x-w) <= 0 or abs(y+v/2 - x-w/2) < 1.5: continue
        if any(over(y, v, *q) for q in taps.get(t, ())): continue
        if any(l.tick <= t <= l.last and over(y, v, *l.at(t)) for l in c.longs): continue
        # A hand-edited flick may occupy just the exposed part.
        if tip not in ground and any(over(y, v, *q) for q in rows.get(t, ())): continue
        ways.setdefault(tip, set()).add('R' if y > x else 'L')
    for tip, directions in ways.items():
        if len(directions) == 1: yield tip, ground.get(tip), directions.pop()


def trace_pickups(p, c):
    """A long note made from a trace still starts by contact after
    fitting or rebuilding the path. Match both edges: a full-width
    trace on the beat can also cover an unrelated short hold. Leave
    a shared head or a separate strike to the song script."""
    traces, strikes, contacts = set(), {}, set()
    for n in p.notes:
        keys = span(n.cell, n.width)
        if n.trace: traces.add((n.tick, *keys))
        else: strikes.setdefault(n.tick, []).append(keys)
    for l in p.longs:
        if l.kind == 'GUIDE' or not l.head: continue
        keys = span(*l.points[0][1:3])
        if l.trace_head:
            traces.add((l.tick, *keys))
            contacts.add((l.tick, *keys))
        else: strikes.setdefault(l.tick, []).append(keys)
    if not traces: return

    starts = {}
    for t, x, w, kind in c.heads():
        if kind != 'AIR': starts.setdefault(t, []).append((x, w))
    for l in c.longs:
        if l.ex or not l.head or l.kind == 'GUIDE': continue
        t, x, w, _ = l.points[0]
        if (t, x, w) not in traces: continue
        # One trace-headed strip plus an unjudged branch at the
        # same point (透過する温度 MASTER m24). Both start by contact.
        if (t, x, w) in contacts and (x, w) not in strikes.get(t, ()):
            yield l
            continue
        if any(over(x, w, *k) for u in range(t-SLACK, t+SLACK+1) for k in strikes.get(u, ())): continue
        if sum(over(x, w, *k) for k in starts[t]) == 1: yield l


def flick_heads(chart):
    """Plain long heads within a swipe of an overlapping FLK. Check
    the last stroke even if the head and stroke are on opposite sides
    of the middle (東京テディベア APPEND 16.9)."""
    strokes = sorted((n for n in chart.notes if n.kind == 'FLK'), key=lambda n: n.tick)
    if not strokes: return
    times = [chart.seconds(n.tick) for n in strokes]
    for l in chart.longs:
        if l.ex or l.kind == 'GUIDE': continue
        t, x, w, _ = l.points[0]
        s = chart.seconds(t)
        for i in range(bisect_left(times, s) - 1, -1, -1):
            if s - times[i] > SWEEP_SECONDS + 1e-9: break
            f = strokes[i]
            if over(x, w, f.cell, f.width):
                yield l, f
                break


def slide_pickups(chart):
    """A finger following the centre crosses a sensor boundary a
    few frames before a strike. This also catches a slow crossing
    and a slide that has already ended when the next key arrives."""
    entries = []
    for l in chart.longs:
        if l.kind != 'SLD': continue
        release = chart.seconds(l.last)
        for a, b in zip(l.points, l.points[1:]):
            start, stop = a[1] + a[2]/2, b[1] + b[2]/2
            if abs(stop - start) <= .001: continue  # rounding of fractional edges
            left = stop < start
            if left: start, stop = 16-start, 16-stop
            for key in range(floor(start)+1, floor(stop)+1):
                t = a[0] + (b[0] - a[0]) * (key - start) / (stop - start)
                entries.append((chart.seconds(t), 15-key if left else key, release))
    if not entries: return
    entries.sort()
    times = [s for s, _, _ in entries]
    plain = [(n, n.cell, n.width) for n in chart.notes if n.kind == 'TAP']
    plain.extend((l, *l.points[0][1:3]) for l in chart.longs if not l.ex and l.kind != 'GUIDE')
    for n, x, w in plain:
        # The early window is five frames at 60 Hz. A crossing
        # just after a sample is read on the next frame (e.g.
        # a 94 ms lead can register as 78 ms). The release itself
        # rounds to the nearest frame, so it can only be half a
        # frame late. Within two frames the strike is already JC.
        s = chart.seconds(n.tick)
        i = bisect_right(times, s - 6/60 + 1e-9)
        j = bisect_left(times, s - 2/60 - 1e-9)
        for at, cell, release in entries[i:j]:
            if x <= cell < x+w and s - release <= 5.5/60 + 1e-9:
                yield n, cell, s-at
                break


def centred_pulses(chart):
    """A stationary centre on a sensor boundary can wobble by half
    a thousandth after rounding the left edge and width separately.
    Keep both sides symmetric where a plain strike can catch it."""
    plain = [(n.tick, n.cell, n.width) for n in chart.notes if n.kind == 'TAP']
    plain.extend(l.points[0][:3] for l in chart.longs if l.kind != 'GUIDE' and not l.ex)
    strikes = {}
    for t, x, w in sorted(plain):
        for key in range(int(x), int(x+w)+1): strikes.setdefault(key, []).append(t)

    def twice(q):
        # Integer thousandths of a key, using the file's rounding.
        return 2*round(1000*round(q[1], 3)) + round(1000*round(q[2], 3))

    def centre(q):
        mid = twice(q[1])
        key = round(mid / 2000)
        if abs(mid - 2000*key) <= 1: return key

    for l in chart.longs:
        if l.kind != 'SLD': continue
        for mid, points in groupby(enumerate(l.points), centre):
            if mid not in strikes: continue
            part = list(points)
            # A constant offset on its own never crosses a boundary.
            if len(part) < 2 or len({twice(q) for _, q in part}) == 1: continue
            a, b = part[0][1][0], part[-1][1][0]
            ticks = strikes[mid]
            j = bisect_right(ticks, a)
            if j == len(ticks) or chart.seconds(ticks[j]) - chart.seconds(b) > 6/60: continue
            for j, (u, x, w, show) in part:
                if show or j in (0, len(l.points)-1): continue
                width = round(2*(mid - round(x, 3)), 3)
                if 0 < width != round(w, 3) and x+width <= 16+1e-9:
                    yield l, j, width


def guard(chart):
    """ExTAPs for the notes a SLIDE is swept into just before they are struck:
    the hand on it presses their keys early, which CHUNITHM takes for the note
    (a FAST ATTACK; PJSK waits for a better one). An ExTAP has no early."""
    swept = 0
    for l, _ in flick_heads(chart):
        l.ex = True
        swept += 1
    for n, _, _ in slide_pickups(chart):
        if isinstance(n, Long): n.ex = True
        else: n.kind = 'CHR'
        swept += 1
    slides = [l for l in chart.longs if l.kind == 'SLD']
    for n in chart.notes + [l for l in chart.longs if not l.ex]:
        long = isinstance(n, Long)
        if not long and n.kind != 'TAP': continue
        cell, w = n.points[0][1:3] if long else (n.cell, n.width)
        for l in slides:
            if l is n or not l.tick < n.tick <= l.last + SLACK: continue
            way = [l.at(t) for t in range(l.tick, min(l.last, n.tick) + 1) if chart.seconds(n.tick) - chart.seconds(t) <= SWEPT_SECONDS]
            # (either edge: a slide that only widens or narrows on one side sweeps those keys too)
            lefts, rights = [a for a, _ in way], [a + v for a, v in way]
            if not way or max(max(lefts) - min(lefts), max(rights) - min(rights)) < 0.8 or max(min(a + v, cell + w) - max(a, cell) for a, v in way) < 0.8: continue
            if long: n.ex = True
            else: n.kind = 'CHR'
            swept += 1
            break
    if swept:
        gold = {(n.tick, n.cell, n.width) for n in chart.notes if n.kind == 'CHR'}
        for l in chart.lines:
            if l.target == 'TAP' and l.points[0][:3] in gold: l.target = 'CHR'
    for l, i, width in centred_pulses(chart):
        t, x, _, _ = l.points[i]
        l.points[i] = (t, x, width, False)
    clear_landings(chart)
    unrushed(chart)
    return swept


def lower_tip(line):
    """Bring the last beat of a lift down to a real strike. A flat ASC
    loses the pink bar but its bright centre still crosses the key in
    perspective (0709 APPEND m73). Preserve the beat and both edges."""
    points = line.points
    end = points[-1][0]
    last_action = next((p[0] for p in reversed(points[:-1]) if p[4]), points[0][0])
    start = max(end - RES // 4, last_action)
    for i, (a, b) in enumerate(zip(points, points[1:]), 1):
        if a[0] < start < b[0]:
            f = (start - a[0]) / (b[0] - a[0])
            x, w, h = (p + (q - p) * f for p, q in zip(a[1:4], b[1:4]))
            points.insert(i, (start, *control_span(x, w), h, False))
            break
    for i, (t, x, w, h, _) in enumerate(points):
        if t > start:
            points[i] = (t, x, w, 1 + (h - 1) * (end - t) / (end - start), False)


def clear_cuts(z, blocked):
    """Keep the visible trail and the safe runs of cuts on its path.
    A five-tick burst is a single flourish on its pickup (Sage m9.75).
    Dropping just its first plate would leave the rest in front of it."""
    if not (z.interval == 1 and z.duration <= 5):
        for skip, group in groupby(enumerate(z.plates()), lambda item: item[0] in blocked):
            if skip: continue
            run = [p for _, p in group]
            for part in ([run] if z.interval < 48 else [[p] for p in run]):
                a, x, w, h = part[0]
                b, y, v, k = part[-1]
                yield Crush(a, *control_span(x, w), h, max(1, b-a), *control_span(y, v),
                            k, z.interval if a < b else 38400, 'NON')
    if z.color != 'NON':
        z.interval = 0
        yield z


def clear_landings(chart):
    """Keep the ground. Silence only the conflicting AIR ACTION or
    plate, after the song script has placed both hands and all paths."""
    blocked = {}
    for obj, i, (t, _, _), (u, _, _, kind) in list(air_obstructions(chart)):
        if isinstance(obj, Crush):
            blocked.setdefault(id(obj), set()).add(i)
            continue
        obj.points[i] = (*obj.points[i][:4], False)
        if i == len(obj.points) - 1 and t == u and kind in ('TAP', 'CHR', 'FLK', 'HLD', 'SLD'):
            lower_tip(obj)

    if not blocked: return
    keep = []
    for z in chart.crushes:
        if id(z) in blocked: keep.extend(clear_cuts(z, blocked[id(z)]))
        else: keep.append(z)
    chart.crushes = keep


def rushing(chart, t):
    """Something in the air arriving at t comes at the player's face: the scroll is fast just before."""
    return max([v for a, d, v in chart.sfl if a < t and a + d > t - RUSH_TICKS] + [1.0]) >= RUSH


def rushed(chart):
    """(tick, what) for each AIR line ending in the air, or AIR CRUSH in the air, that arrives rushing."""
    lands = [(n.tick, n.cell, n.width) for n in chart.notes] + [(l.tick, *l.points[0][1:3]) for l in chart.longs]
    out = [(l.points[-1][0], 'AIR line') for l in chart.lines if rushing(chart, l.points[-1][0])
           and not any(abs(t - l.points[-1][0]) <= SLACK and over(c, v, *l.points[-1][1:3]) for t, c, v in lands)]
    return out + [(z.tick + z.duration, 'AIR CRUSH') for z in chart.crushes if max(z.height, z.height2) >= 2 and rushing(chart, z.tick + z.duration)]


def unrushed(chart):
    """An AIR line that ends in the air, or AIR CRUSH up in the air, must not
    arrive while the scroll is fast (a speed-up, or PJSK's leaps of 10000x):
    its end flies into the player's face (folern 64). It ends before the scroll
    gets fast; a line left shorter than LINE_SECONDS is an AIR on its note, a
    crush left with nothing goes."""
    fast = lambda t: rushing(chart, t)
    def calm(a, b):
        """The latest tick in [a, b] that arrives slowly, or None."""
        return next((t for t in range(b, a - 1, -1) if not fast(t)), None)
    lands = [(n.tick, n.cell, n.width) for n in chart.notes] + [(l.tick, *l.points[0][1:3]) for l in chart.longs]
    for line in list(chart.lines):
        a, (b, cell, w) = line.points[0][0], line.points[-1][:3]
        if not fast(b) or any(abs(t - b) <= SLACK and over(c, v, cell, w) for t, c, v in lands): continue
        t = calm(a, b)
        if t is not None and chart.seconds(t) - chart.seconds(a) >= LINE_SECONDS:
            last = [q for q in line.points if q[0] < t][-1]
            line.points = [q for q in line.points if q[0] < t] + [(t, *last[1:4], False)]
            continue
        chart.lines.remove(line)
        start = next((n for n in chart.notes if n.tick == a and over(n.cell, n.width, *line.points[0][1:3])), None)
        if start: start.air = start.air or 'AIR'
        else:
            l = next((l for l in chart.longs if l.last == a and over(*l.points[-1][1:3], *line.points[0][1:3])), None)
            if l: l.air = l.air or 'AIR'
    for z in list(chart.crushes):
        if max(z.height, z.height2) < 2 or not fast(z.tick + z.duration): continue
        t = calm(z.tick, z.tick + z.duration)
        if t is None or t <= z.tick: chart.crushes.remove(z); continue
        f = (t - z.tick) / z.duration
        z.cell2, z.width2, z.height2 = (z.cell + (z.cell2 - z.cell) * f, z.width + (z.width2 - z.width) * f, z.height + (z.height2 - z.height) * f)
        z.duration = t - z.tick


def control_span(x, w):
    """Round a hidden point for c2s. At the right wall both values
    can round up by half a thousandth, putting the edge at 16.001.
    Limit the rounded width only for an in-bounds point so a
    genuine overshoot is still reported (彗惺 MASTER m36)."""
    left = round(x, 3)
    if x + w <= 16 + 1e-9: w = min(w, 16 - left)
    return left, round(w, 3)


def bend(a, b, g, was=None, through=()):
    """The control points between a and b (tick, cell, width on the keys) along
    g, PJSK's path: a point in each of its corners, and in a curve as many as
    it takes to be one (within CURVE keys). They lie between the keys; the ends
    do not, and what the rounding moved those by wears off along the way. was:
    the (cell, width) of the ends in PJSK, where it jumps at one and g has two.
    through: keep control points at these trace ticks when sampling a guide."""
    off = []
    for (t, cell, w), (c, v) in zip((a, b), was or (g.at(a[0]), g.at(min(b[0], g.last)))):
        off.append((cell - c, w - v))
    ts = set(through)
    for k, (p, q) in enumerate(zip(g.points, g.points[1:])):
        if q[0] <= a[0] or p[0] >= b[0]: continue
        n = 1
        if k < len(g.ease) and g.ease[k] in (1, 2):
            most = max(abs(q[1] - p[1]), abs(q[1] + q[2] - p[1] - p[2]))
            n = max(1, min((q[0] - p[0]) // 2, ceil((most / 4 / CURVE) ** 0.5)))
        for i in range(n + 1):
            t = p[0] + round((q[0] - p[0]) * i / n)
            if not any(abs(t - u) < STEP for u in through): ts.add(t)
    out = []
    for t in sorted(ts):
        if not a[0] + 2 <= t <= b[0] - 2 or out and t - out[-1][0] < 2: continue
        u = (t - a[0]) / (b[0] - a[0]); c, v = g.at(t)
        left = max(0, c + off[0][0] + (off[1][0] - off[0][0]) * u)
        width = min(16 - left, v + off[0][1] + (off[1][1] - off[0][1]) * u)
        out.append((t, *control_span(left, width), False))
    return out


def sweep_edges(points, notes, guides):
    """A sweep has two continuous edges. The traces are samples of them,
    not a succession of independently rounded keys. Keep every node on its
    tick, with its visibility, and never blend across a change of direction."""
    mid = lambda n: n.cell + n.width / 2
    def turn(a, b, c): return (mid(b) - mid(a)) * (mid(c) - mid(b)) < -0.001

    # A zigzag that turns at every sample has no intervening stroke
    # to reshape. Keep the sharp corners even under an eased guide.
    if all(turn(*triple) for triple in zip(notes, notes[1:], notes[2:])): return points

    def error(n, path):
        x, w = path.at(n.tick)
        return max(abs(x - n.cell), abs(x + w - n.cell - n.width))

    def fits(path):
        return all(error(n, path) <= 4/3 + CURVE and over(*path.at(n.tick), n.cell, n.width) for n in notes)

    # A straight guide can carry alternating wide and narrow tiles.
    # Fit its two sides, retaining every timed reversal and visible step.
    ticks = {q[0] for q in points}
    turns = {b.tick for a, b, c in zip(notes, notes[1:], notes[2:]) if turn(a, b, c)}
    for g in guides:
        if any(g.ease) or len(g.points) >= len(points): continue
        corners = {q[0] for q in g.points}
        if not turns <= corners <= ticks: continue
        knots = [(t, *span(x, w), True) for t, x, w, _ in g.points]
        if any(p[0] >= q[0] for p, q in zip(knots, knots[1:])): continue
        if len({x for _, x, _, _ in knots}) == 1: continue
        path = Long('SLD', knots)
        if any(v and path.at(t) != (x, w) for t, x, w, v in points): continue
        if fits(path):
            return [(t, *control_span(*path.at(t)), v) for t, _, _, v in points]

    # A matching eased guide describes the curve better than its sparse
    # traces. Only follow it if it stays within one lane of both edges.
    if not any(q[3] for q in points[1:-1]) and all(q[0] - p[0] >= STEP for p, q in zip(points, points[1:])):
        lo, hi = 0, len(points) - 1
        while lo < hi and points[lo][1:3] == points[lo + 1][1:3]: lo += 1
        while hi > lo and points[hi][1:3] == points[hi - 1][1:3]: hi -= 1
        a, b = points[lo], points[hi]
        for g in guides:
            if lo >= hi or not any(g.ease) or any(p[0] == q[0] and p[1:3] != q[1:3] for p, q in zip(g.points, g.points[1:])): continue
            if not turns <= {q[0] for q in g.points}: continue
            if span(*g.points[0][1:3]) != a[1:3] or span(*g.points[-1][1:3]) != b[1:3]: continue
            via = bend(a[:3], b[:3], g, through={n.tick for n in notes[lo + 1:hi]})
            path = Long('SLD', points[:lo + 1] + via + points[hi:])
            if fits(path): return path.points

    # Fit both sides in time, splitting at the worst miss until each edge
    # is within half a PJSK lane. Keep turns, stops and width pulses exact.
    out = list(points)
    def fit(i, j):
        if j <= i + 1: return
        line = Long('SLD', [points[i], points[j]])
        miss, k = max((error(notes[k], line), k) for k in range(i + 1, j))
        if miss > 2/3 + 0.001:
            fit(i, k)
            fit(k, j)
        else:
            for k in range(i + 1, j):
                t = points[k][0]
                x, w = line.at(t)
                out[k] = (t, *control_span(x, w), False)

    i = 0
    for k, (p, q, r) in enumerate(zip(notes, notes[1:], notes[2:]), 1):
        pulse = (q.width - p.width) * (r.width - q.width) < -0.001
        stop = (q.cell, q.width) in ((p.cell, p.width), (r.cell, r.width))
        if points[k][3] or turn(p, q, r) or pulse or stop:
            fit(i, k)
            i = k
    fit(i, len(points) - 1)
    return out


def sweep_paths(p, c):
    """Yield (SLIDE, fitted points) for untouched runs of rounded traces.
    Both sweeps() and hand edits make these. Exclude real long notes, even
    ones with traces on them, and paths already shaped by hand."""
    keys = {(n.tick, *span(n.cell, n.width)): n for n in p.notes}
    heads, guides = {}, {}
    for g in p.longs:
        if g.kind == 'GUIDE': guides.setdefault((g.tick, g.last), []).append(g)
        else: heads.setdefault(g.tick, []).append(g)
    for l in c.longs:
        if l.kind != 'SLD' or len(l.points) < 3 or all(q[3] for q in l.points): continue
        if any(over(*l.points[0][1:3], *g.points[0][1:3]) for g in heads.get(l.tick, ())): continue
        notes = [keys.get(q[:3]) for q in l.points]
        if not notes[0] or any(not n or not n.trace for n in notes[1:]): continue
        points = sweep_edges(l.points, notes, guides.get((l.tick, l.last), ()))
        if points != l.points: yield l, points


def sweep_relays(p, c):
    """Yield sweeps without a visible step, with the ticks of their traces.
    A hand-drawn path can have fewer or more control points than samples.
    Don't mistake a trace crossing a real long note for its path."""
    notes, heads = {}, {}
    for n in p.notes: notes.setdefault(n.tick, []).append(n)
    for g in p.longs:
        if g.kind != 'GUIDE': heads.setdefault(g.tick, []).append(g)
    ticks = sorted(notes)
    for l in c.longs:
        if l.kind != 'SLD' or any(q[3] for q in l.points[1:-1]): continue
        if any(abs(g.last - l.last) <= APART and over(*g.points[0][1:3], *l.points[0][1:3])
               for g in heads.get(l.tick, ())): continue

        def follows(t, trace=True):
            x, w = l.at(t)
            return any((n.trace or not trace) and over(x, w, n.cell, n.width)
                       and max(abs(x - n.cell), abs(x + w - n.cell - n.width)) <= 4/3 + CURVE
                       for n in notes.get(t, ()))
        samples = [t for t in ticks[bisect_right(ticks, l.tick):bisect_left(ticks, l.last)] if follows(t)]
        if not samples: continue
        centre = (l.tick + l.last) / 2
        starts = follows(l.tick, False)
        if follows(l.last) and (starts or samples[0] <= centre):
            yield l, samples
        elif starts and len(samples) >= 2 and samples[-1] >= centre:
            yield l, samples


def show_steps(l, ticks):
    """Show the beat on the fitted path. Only SLCs can fall between keys.
    Prefer a turn or an integral sample to rounding each tile separately."""
    by = {q[0]: q for q in l.points}
    for t in ticks:
        if t not in by: by[t] = (t, *l.at(t), False)
    path = sorted(by.values())
    samples = set(ticks)
    steps = {l.tick, l.last}
    mid = lambda q: q[1] + q[2] / 2
    turns = [b[0] for a, b, c in zip(path, path[1:], path[2:]) if b[0] in samples and (
        (mid(b) - mid(a)) * (mid(c) - mid(b)) < -.001 or (b[2] - a[2]) * (c[2] - b[2]) < -.001)]
    # In a shaken stroke the corners can be only a few ticks apart.
    # Keep them all, but put blue bars on the beat, clear of each other.
    for t in sorted(turns, key=lambda t: (t % 24 != 0, t % 12 != 0)):
        if all(abs(t - s) >= RES / 24 for s in steps): steps.add(t)

    def place(a, b):
        if len(steps) > 2 and b - a <= RES / 4: return
        def cost(t):
            _, x, w, _ = by[t]
            miss = max(abs(x - edge(x)), abs(x + w - edge(x + w)))
            return miss + .5 * abs((t - a) / (b - a) - .5)
        t = min((t for t in ticks if a < t < b), key=cost, default=None)
        if t is not None:
            steps.add(t)
            place(a, t)
            place(t, b)

    fixed = sorted(steps)
    for a, b in zip(fixed, fixed[1:]): place(a, b)

    # Shift a whole stroke with the step. Use progress along the curve
    # so that a constant width stays constant, even half a key off-grid.
    fixed = sorted(steps)
    for t in steps - {l.tick, l.last}:
        _, x, w, _ = by[t]
        left = edge(x)
        width = max(1, round(w) if abs(w - round(w)) < .001 else edge(x + w) - left)
        left = min(left, 16 - width)
        by[t] = (t, left, width, True)

    old = {q[0]: q for q in path}
    for t, x, w, shown in path:
        if t in steps: continue
        i = bisect_left(fixed, t)
        a, b = fixed[i - 1], fixed[i]
        def shift(value):
            v, lo, hi = value(old[t]), value(old[a]), value(old[b])
            u = (t - a) / (b - a)
            if abs(hi - lo) > .001 and 0 <= (v - lo) / (hi - lo) <= 1:
                u = (v - lo) / (hi - lo)
            return v + (value(by[a]) - lo) * (1 - u) + (value(by[b]) - hi) * u
        width = max(1, round(shift(lambda q: q[2]), 3))
        left = round(max(0, min(16 - width, shift(mid) - width / 2)), 3)
        by[t] = (t, left, width, shown)
    return sorted(by.values())


def tail_traces(p, c):
    """Yield a converted trace on a release and whether the tails cover
    all its keys. A wider sweep may still need a FLK beside the release."""
    ends = {}
    for l in c.longs:
        t, x, w, _ = l.points[-1]
        ends.setdefault(t, set()).update(range(round(x), round(x + w)))
    traces, strikes = {}, {}
    for n in p.notes:
        if n.tick in ends:
            x, w = span(n.cell, n.width)
            group = traces if n.trace and not n.flick else strikes
            group.setdefault(n.tick, set()).update(range(x, x + w))
    # Keep real attacks and AIR line anchors even if a trace shares them.
    anchors = {l.points[0][:3] for l in c.lines}
    for n in c.notes:
        t = n.tick
        if t not in traces or n.air or (t, n.cell, n.width) in anchors: continue
        keys = set(range(round(n.cell), round(n.cell + n.width)))
        if keys.intersection(strikes.get(t, ())): continue
        if keys & traces[t] & ends[t]:
            yield n, keys <= traces[t] and keys <= ends[t]


def glide_points(knots, width, taken):
    """Interpolate a constant-width strip through timed anchors."""
    speeds = [(y - x) / (b - a) for (a, x), (b, y) in zip(knots, knots[1:])]
    points = []
    for i, ((a, x), (b, y)) in enumerate(zip(knots, knots[1:])):
        points.append((a, x, width, True))
        v = speeds[i]
        if not v: continue
        # Monotone cubic Hermite interpolation. Use the harmonic mean
        # of like-signed slopes so a slow interval cannot overshoot.
        def tangent(j):
            if not 0 <= j < len(speeds) or speeds[j] * v < 0: return v
            return 2 * speeds[j] * v / (speeds[j] + v)
        l, r = ((tangent(j) - v) * (b - a) for j in (i - 1, i + 1))
        curvature = max(abs(4*l + 2*r), abs(2*l + 4*r))
        n = min((b - a) // STEP, ceil((curvature / (8 * CURVE)) ** .5))
        for k in range(1, n):
            t = a + round((b - a) * k / n)
            u = (t - a) / (b - a)
            cell = x + u * (y - x) + u * (1 - u) * ((1 - u)*l - u*r)
            if (t, round(cell, 3), width) not in taken:
                points.append((t, round(cell, 3), width, False))
    points.append((*knots[-1], width, True))
    return points


def approach(points, cell, width, notes):
    """Move the tip to a shared step. Fade the shift out towards
    the preceding turn or stationary part. Stop even earlier if
    the wider path would reach a previously clear tap."""
    t, x, w, _ = points[0]
    end, fixed = points[-1][:2]
    path = Long('SLD', sorted(points))
    # On an eased arc a shift proportional to time adds a kink
    # at the stationary end (ザムザ MASTER m38). Scale a uniform
    # strip by its original travel. Straight legs stay straight.
    uniform = all(p[2] == width for p in points)
    def moved(tick, a, v):
        q = (a - fixed) / (x - fixed) if uniform and x != fixed else (end - tick) / (end - t)
        return control_span(a + q*(cell-x), v + q*(width-w))
    for n in notes:
        if n.kind not in ('TAP', 'CHR') or not min(t, end) < n.tick < max(t, end): continue
        a, v = path.at(n.tick)
        if not over(n.cell, n.width, a, v) and over(n.cell, n.width, *moved(n.tick, a, v)):
            end, fixed = n.tick, a
    out = [(t, cell, width, True)]
    for i, (u, a, v, _) in enumerate(points[1:], 1):
        if abs(u - t) >= abs(end - t):
            if u != end: out.append((end, *path.at(end), False))
            out.extend(points[i:])
            break
        out.append((u, *moved(u, a, v), False))
    return out


def join_diagonals(p, c):
    """At a corner-to-corner join, let a single visible step
    cover parts of both tips. Keep any genuine tap beside it."""
    for a, b, start, end, x, w in sorted(diagonal_links(c), key=lambda link: link[0].last, reverse=True):
        t = a.last
        if p is not None:
            # 0731 MASTER m34: one hand finishes a judged slide
            # as the other strikes a marked critical head beside it.
            if b.ex and any(l.kind != 'GUIDE' and l.head and not l.trace_head and l.ex and
                            l.tick == t and span(*l.points[0][1:3]) == b.points[0][1:3] for l in p.longs) and any(
                    l.kind != 'GUIDE' and l.end and l.last == t and
                    span(*l.points[-1][1:3]) == a.points[-1][1:3] for l in p.longs): continue
            # A TAP may have provided an otherwise unjudged head.
            # Keep it until the song script places the strike.
            if any(n.tick == t and not n.trace and over(n.cell, n.width, *b.points[0][1:3])
                   and not any(k.tick == t and over(k.cell, k.width, n.cell, n.width) for k in c.notes)
                   for n in p.notes): continue
        # Work in ticks: in a run of three the second join may
        # already have added control points to the middle strip.
        i = next(i for i, q in enumerate(a.points) if q[0] == start)
        j = next(j for j, q in enumerate(b.points) if q[0] == end)
        left = approach(a.points[i:][::-1], x, w, c.notes)[::-1]
        right = approach(b.points[:j+1], x, w, c.notes)
        # Ease the rounding of an odd width across the two
        # approaches. Keep all existing beats and sharp turns.
        corner = left + right[1:]
        if all(q[2] == w for q in corner):
            visible = {q[0] for q in corner if q[3]}
            taken = {q[:3] for l in c.longs if l is not a and l is not b for q in l.points}
            curve = glide_points([q[:2] for q in corner], w, taken)
            corner = [(u, k, v, u in visible) for u, k, v, _ in curve]
        a.points = a.points[:i] + corner + b.points[j+1:]
        a.air = b.air
        c.longs.remove(b)


def hold_restrikes(p, c):
    """A stationary SLIDE tip on the centre of a genuine HOLD head.
    An unjudged tip can leave a little room for the strike. Exclude
    consecutive short holds and any release carrying a lift."""
    if p is None: return
    tips = {(l.last, *span(*l.points[-1][1:3])) for l in p.longs if l.kind != 'GUIDE' and not l.end}
    heads = {(l.tick, *span(*l.points[0][1:3])) for l in p.longs
             if l.kind == 'HLD' and l.head and not l.trace_head and l.last-l.tick >= STEP}
    lifts = {l.points[0][:3] for l in c.lines}
    ends = {}
    for l in c.longs:
        if l.kind != 'SLD' or l.air: continue
        t, x, w = tail = l.points[-1][:3]
        if tail not in tips or tail in lifts or l.points[-2][1:3] != (x, w): continue
        # One sample for the release, one clear, then the new
        # press. Six ticks alone can be a single frame at 224 BPM.
        off = t-APART
        while off >= l.points[-2][0]+STEP and c.seconds(t)-c.seconds(off) < 2/60-1e-9:
            off -= 1
        if off >= l.points[-2][0]+STEP: ends.setdefault(t, []).append((l, off))
    for h in c.longs:
        if h.kind != 'HLD' or h.points[0][:3] not in heads: continue
        t, x, w, _ = h.points[0]
        for l, off in ends.get(t, ()):
            y, v = l.points[-1][1:3]
            if v <= w and 2*y+v == 2*x+w: yield l, h, off


def separate_starts(p, links):
    """Leave a rest before a real chord, or between real attacks
    when another strike marks the release. A trace on its own
    can be picked up by the finger that is already there."""
    if p is None or not links: return
    heads, taps, attacks, ends = {}, {}, {}, {}
    tips, dots, presses, pauses = set(), set(), set(), set()
    for l in p.longs:
        if l.kind == 'GUIDE': continue
        tip = span(*l.points[-1][1:3])
        if l.kind == 'HLD' and l.trace_head: pauses.add((l.last, *tip))
        if l.end: tips.add((l.last, *tip))
        else: ends.setdefault(l.last, []).append(tip)
        if not l.head or l.trace_head: continue
        keys = span(*l.points[0][1:3])
        presses.add((l.tick, *keys))
        if l.last - l.tick < 2: continue
        heads.setdefault(l.tick, []).append(keys)
        attacks.setdefault(l.tick, []).append(keys)
    for n in p.notes:
        keys = span(n.cell, n.width)
        if n.trace:
            dots.add((n.tick, *keys))
            continue
        presses.add((n.tick, *keys))
        taps.setdefault(n.tick, set()).add(keys)
        attacks.setdefault(n.tick, []).append(keys)
    ticks = sorted(attacks)
    for a, b in links:
        t, x, w, _ = b.points[0]
        u, side, width, _ = a.points[-1]
        # 0765 MASTER m14 and 16: sliding into a stationary hold
        # leaves the opposite hand's adjacent attack independent.
        if (t == u and (u, side, width) in pauses and (x, w) in heads.get(t, ())
                and (x, w) != (side, width) and a.points[-2][1:3] == (side, width)):
            yield id(a), id(b)
            continue
        if t <= u: continue
        gap = p.seconds(t) - p.seconds(u)
        # A narrow trace run finishes at the edge. The new wide
        # attack can be taken anywhere on the field (CHAOS m13).
        if (gap >= SWEEP_SECONDS - 1e-9 and w >= max(8, 2*width)
                and (u, side, width) in dots and (t, x, w) in presses):
            yield id(a), id(b)
            continue
        # A slowdown can make a long rest look short. A real
        # release, a separate strike beside it, then a new trace.
        if (gap >= NEXT_SECONDS and (u, side, width) in tips and (t, x, w) in dots
                and any(not over(side, width, *k) for k in attacks.get(u, ()))):
            yield id(a), id(b)
            continue
        original = [(y, v) for y, v in heads.get(t, ()) if y <= x and x+w <= y+v]
        if not original: continue
        # An attack placed beside the other tip must not join back
        # to the previous turn of the same hand (イガク m52.5).
        if any(y <= k and k+r <= y+v and not over(x, w, k, r)
               for y, v in original for k, r in ends.get(t, ())):
            yield id(a), id(b)
            continue
        # Both sides of a simultaneous long chord have to start
        # together, even after a hand-edited early release.
        if any(not over(x, w, *k) for k in heads[t]):
            yield id(a), id(b)
            continue
        if gap < SWEEP_SECONDS - 1e-9: continue
        # The same tap beside both tips is a repeat on the other
        # hand. Keep the step through it (酔いどれ知らず m4).
        if taps.get(u, set()).intersection(taps.get(t, ())): continue
        # A tap beside the release can overlap the *next* attack
        # when a staircase steps across the field (ダーリン m11).
        for s in ticks[bisect_left(ticks, u):bisect_right(ticks, t)]:
            key = a.points[-1][1:3] if s == u else (x, w)
            if any(not over(*key, *k) for k in attacks[s]):
                yield id(a), id(b)
                break


def continue_slides(c, p=None):
    """Join one incoming path to one outgoing path. Match the closest
    tips first at a fan or crossing. A lift or an AIR line needs a
    decision in the song script before its support can go away."""
    anchors = {l.points[0][:3] for l in c.lines}
    def order(pair):
        a, b = pair
        t, x, w, _ = a.points[-1]
        u, y, v, _ = b.points[0]
        return u - t, abs(x - y) + abs(x + w - y - v)
    pairs = sorted(slide_links(c), key=order)
    separate = set(separate_starts(p, pairs))
    used, starts, links = set(), set(), []
    for a, b in pairs:
        if (id(a), id(b)) in separate: continue
        if a.air or a.points[-1][:3] in anchors or id(a) in used or id(b) in starts: continue
        used.add(id(a))
        starts.add(id(b))
        links.append((a, b))

    # Work backwards so a run of three or more inherits its very last
    # release. Show the next head as a step and keep the old approach
    # hidden, even where the width changes on the beat.
    for a, b in sorted(links, key=lambda link: link[1].tick, reverse=True):
        t, x, w, _ = a.points.pop()
        u, y, v, _ = b.points[0]
        # Keep a real hit beside the step clear until the strip opens.
        # The body still has its full width two ticks later.
        beside = u - t <= STEP and w < v and any(n.tick == u and n.kind in ('TAP', 'CHR')
                 and over(y, v, n.cell, n.width) and not over(x, w, n.cell, n.width) for n in c.notes)
        if beside or t == u and w > v:
            # The wide release may cover a trace outside the new head
            # (0744 MASTER m17.875). Narrow only after the step.
            a.points.append((u, x, w, True))
            if b.points[1][0] > u + STEP:
                a.points.append((u + STEP, y, v, False))
            a.points.extend(b.points[1:])
        else:
            end = min(t, u - STEP)
            if (t < u or (x, w) != (y, v)) and end > a.last:
                a.points.append((end, x, w, False))
            a.points.append((u, y, v, True))
            a.points.extend(b.points[1:])
        a.air = b.air
    c.longs = [l for l in c.longs if id(l) not in starts]


def finish(p, c):
    """Fit merged traces and check releases after hand edits, then protect
    the keys the finished SLIDEs sweep into."""
    if p is not None:
        for l in late_branches(p, c):
            l.points[0] = (l.tick-1, *l.points[0][1:])
        for l, points in sweep_paths(p, c): l.points = points
        for l, ticks in sweep_relays(p, c): l.points = show_steps(l, ticks)
        # 0135 APPEND m22-25: even a critical trace at an unjudged end
        # passes under the held hand. An ExTAP would need a fresh press.
        for n, covered in list(tail_traces(p, c)):
            if covered: c.notes.remove(n)
    continue_slides(c, p)
    join_diagonals(p, c)
    if p is not None:
        for _, n, direction in guided_swipes(p, c):
            if n is not None: n.kind, n.flick = 'FLK', direction
        for l in trace_pickups(p, c): l.ex = True
        # Only after all joins: a tap beside a relay is still
        # a separate strike even if the draft head matched it.
        for n, arms in list(shared_heads(p, c)):
            gold = n.kind == 'CHR' or any(l.ex for l in arms)
            for l in arms: l.ex = gold
            c.notes.remove(n)
    guard(c)
    return c.sort()


def path(l):
    """A long note's nodes: judged ones, and those where it stands still or
    jumps, on the keys; between them as PJSK draws it (bend)."""
    P, keep = l.points, {0, len(l.points) - 1}
    for k in range(1, len(P)):
        if P[k][3]: keep.add(k)
        still = P[k][1:3] == P[k - 1][1:3] and P[k][0] - P[k - 1][0] >= 8
        if still or P[k][0] - P[k - 1][0] <= 2 and P[k][1:3] != P[k - 1][1:3]: keep |= {k - 1, k}
    keep = sorted(keep)
    pts = [(P[0][0], *span(*P[0][1:3]), True)]
    for i, j in zip(keep, keep[1:]):
        a, b = P[i], P[j]
        eased = any(k < len(l.ease) and l.ease[k] in (1, 2) for k in range(i, j))
        if b[0] - a[0] >= 6 and (eased or j > i + 1): pts += bend((a[0], *span(*a[1:3])), (b[0], *span(*b[1:3])), l, (a[1:3], b[1:3]))
        pts.append((b[0], *span(*b[1:3]), b[3]))
    # PJSK jumps aside within a tick; here the jump takes STEP ticks.
    out = [pts[0]]
    for q in pts[1:]:
        t = q[0]
        if t <= out[-1][0]:
            if q[1:3] == out[-1][1:3]: continue
            t = out[-1][0] + STEP
            # Shaken to and fro many times a tick, it would fall behind for good.
            if t > q[0] + 4 * STEP and not q[3]: continue
        out.append((t, *q[1:]))
    if out[-1][0] > l.last:   # none past the end
        end, late = out.pop(), None
        while len(out) > 1 and out[-1][0] > l.last - STEP: late = out.pop()
        if late and out[-1][0] < l.last - STEP: out.append((l.last - STEP, *late[1:]))
        out.append((l.last, *end[1:]))
    return out


def thin_airs(chart):
    """Of AIRs one hand cannot make one by one, the last is kept."""
    rows = [[], []]
    for n in chart.notes + chart.longs:
        if not n.air: continue
        if isinstance(n, Note): t, cell, w = n.tick, n.cell, n.width
        else:
            t = n.last
            # a fling over the field is the hand it starts from, unless it starts in the middle
            cell, w = n.points[0][1:3]
            if chart.seconds(n.last) - chart.seconds(n.tick) >= 0.1 or abs(cell + w / 2 - 8) < 2: cell, w = n.points[-1][1:3]
        rows[cell + w / 2 >= 8].append((t, n))
    for row in rows:
        row.sort(key=lambda x: x[0])
        for (a, n), (b, _) in zip(row, row[1:]):
            if b > a and chart.seconds(b) - chart.seconds(a) < AIR_GAP: n.air = ''


def held_down(chart):
    """No AIR where both hands have to stay down: PJSK flicks with a finger there
    (Sage 9: two holds begin at the edges under two flicks between)."""
    for n in chart.notes + chart.longs:
        if n.air and pinned(chart, n.tick if isinstance(n, Note) else n.last): n.air = ''


def held(p):
    """A note, then traces on the very same keys, each soon after the one before: PJSK passes
    them with the finger left down. One HOLD from the note to the last trace, not a FLK each
    (怪獣になりたい 19.375: a critical tap, then a critical trace there every 1/24; 54: a tap and
    a trace 1/32 after it). Not where a long note holds those keys already: there they are its steps."""
    # Keep the origin separate from PJSK's critical flag. A hand already
    # resting on a trace needs an ExTAP even when the trace is ordinary.
    trace_heads = set()
    notes, gone = sorted(p.notes, key=lambda n: n.tick), set()
    holding = lambda n: any(l.kind != 'GUIDE' and l.tick - SLACK <= n.tick <= l.last + SLACK and over(n.cell, n.width, *l.at(min(max(n.tick, l.tick), l.last))) for l in p.longs)
    for i, n in enumerate(notes):
        if id(n) in gone or n.flick or holding(n): continue
        run, rub = [n], False
        for m in notes[i + 1:]:
            if p.seconds(m.tick) - p.seconds(run[-1].tick) > HELD_SECONDS: break
            if m.trace and not m.flick and m.tick > run[-1].tick and abs(m.cell - n.cell) < 0.01 and abs(m.width - n.width) < 0.01: run.append(m)
            # one between them over part of the same keys: a rub to and fro (地球最後の告白を 53.5), not a finger held
            elif m.trace and m.tick > n.tick and over(m.cell, m.width, n.cell, n.width): rub = True; break
        if len(run) < 2 or rub: continue
        gone.update(id(m) for m in run)
        if n.trace: trace_heads.add((n.tick, n.cell, n.width))
        p.longs.append(Long('HLD', [(n.tick, n.cell, n.width, True), (run[-1].tick, n.cell, n.width, True)], ex=n.crit, ease=[0, 0]))
    p.notes = [n for n in p.notes if id(n) not in gone]
    p.longs.sort(key=lambda l: l.tick)
    return trace_heads


def draft(p, hxd=False, trace='FLK', crit_trace='CHR', trails=True):
    """trace, crit_trace: what a trace on its own becomes."""
    # held() consumes repeated traces and the long-note pass inserts nodes.
    # Keep the source intact for checking the final sweeps after hand edits.
    p = deepcopy(p)
    c = Chart(bpms=list(p.bpms), mets=list(p.mets), sfl=list(p.sfl), name=p.name)
    trace_heads = held(p)
    # Without a head and an end it is held all the same; a flash of it is not.
    # A long note of no length is one to strike, if it has a head.
    for l in [l for l in p.longs if l.kind != 'GUIDE' and l.last - l.tick < 2 and l.head]:
        if not any(abs(n.tick - l.tick) <= SLACK and over(n.cell, n.width, *l.points[0][1:3]) and not n.trace for n in p.notes): p.notes.append(Note('TAP', l.tick, *l.points[0][1:3], flick=l.flick, crit=l.ex))
    # What is drawn on the held notes is taken out first: its strokes meet too.
    longs, drawn = marks([l for l in p.longs if l.kind != 'GUIDE' and l.last - l.tick >= 2])
    longs = [l for l in longs if (l.head or l.end or c.seconds(l.last) - c.seconds(l.tick) >= 0.1)]
    for l in longs:
        under = None if l.head else next((n for n in p.notes if 0 < l.tick - n.tick <= SLACK and over(n.cell, n.width, *l.points[0][1:3])), None)
        if under: l.points[0] = (under.tick, *l.points[0][1:])
    longs, more = marks(joined(longs))
    drawn += more
    guides = [l for l in p.longs if l.kind == 'GUIDE']
    stair, steps = stairs(p.notes, longs), []
    # A trace laid on a long note is a step of it.
    on_long = set()
    for i, n in enumerate(p.notes):
        if not n.trace or n.flick or any(n is s for s in stair): continue
        for l in longs:
            if not l.tick - SLACK <= n.tick <= l.last + SLACK: continue
            cell, w = l.at(min(max(n.tick, l.tick), l.last))
            # one that leaps about (an effect) is under the trace if it is there a moment before or after
            near = [(cell, w)] + [q[1:3] for q in l.points if abs(q[0] - n.tick) <= NEAR_TICKS]
            a, b = min(q[0] for q in near), max(q[0] + q[1] for q in near)
            if min(n.cell + n.width, b) - max(n.cell, a) < min(n.width, b - a) * 0.6: continue
            # At an unjudged end it may start a swipe. Check the final
            # release after the song script has placed the other hand.
            if not l.end and n.tick >= l.last - SLACK: continue
            on_long.add(i)
            if l.tick + SLACK < n.tick < l.last - SLACK and not any(abs(q[0] - n.tick) <= SLACK and q[3] for q in l.points):
                at = next((k for k, q in enumerate(l.points) if abs(q[0] - n.tick) <= SLACK), None)
                if at is not None: l.points[at] = (*l.points[at][:3], True)   # a node of its own is there
                else:
                    at = next(k for k, q in enumerate(l.points) if q[0] > n.tick)
                    if len(l.ease) >= at: l.ease.insert(at, l.ease[at - 1])
                    l.points.insert(at, (n.tick, cell, w, True))
                if l.kind == 'HLD': l.kind = 'SLD'
            break
    taps = [n for n in p.notes if not n.trace]
    flicked = []
    placed = apart(p, longs, tiles(p.notes))
    for l in longs:
        pts = path(l)
        if id(l) in placed and all(q[1:3] == pts[0][1:3] for q in pts): pts = [(q[0], *placed[id(l)], q[3]) for q in pts]
        kind = 'HLD' if all(q[1:3] == pts[0][1:3] for q in pts) and len(pts) == 2 else 'SLD'
        # The first contact of a trace-headed strip is judged just
        # like the first dot of a stationary trace run (Who? m4).
        ex = (hxd and l.ex) or l.trace_head or l.points[0][:3] in trace_heads
        c.longs.append(Long(kind, pts, ex=ex, air=AIRS.get(l.flick, '')))
        if l.flick: flicked.append(c.longs[-1])
    narrow = set()
    for i, n in enumerate(p.notes):
        if i in on_long: continue
        cell, w = placed.get(id(n)) or span(n.cell, n.width)
        if not n.trace:
            c.notes.append(Note('CHR' if n.crit else 'TAP', n.tick, cell, w, air=AIRS.get(n.flick, '')))
            continue
        if any(n is s for s in stair):
            steps.append(Note('FLK' if not n.crit else 'CHR' if w > 2 else 'TAP', n.tick, cell, w, flick='' if n.crit else 'L' if cell + w / 2 < 8 else 'R')); c.notes.append(steps[-1])
            continue
        # One laid on a note just struck is that note's, and so is one in the
        # same place just after a flick; one inside another is the same swipe.
        # One that has moved on is a key of a sweep, however close: it stays.
        # And a plain one with just the keys a long note ends on is that end: PJSK
        # gives it to the hand that is there. As a FLK it would have to be rubbed.
        if not n.flick and not n.crit and any(-SLACK <= n.tick - l.last <= SLACK + APART and (*l.points[-1][1:3],) == (cell, w) for l in c.longs): continue
        near = [m for m in taps if 0 <= n.tick - m.tick <= SLACK]
        if not n.flick and any(over(n.cell, n.width, m.cell, m.width) for m in near): continue
        if any(m.flick and 0 < n.tick - m.tick <= (24 if n.flick else 6) and m.cell - 0.5 <= n.cell and n.cell + n.width <= m.cell + m.width + 0.5 for m in taps): continue
        if any(m is not n and m.trace and abs(n.tick - m.tick) <= SLACK and m.cell <= n.cell + 0.1 and n.cell + n.width <= m.cell + m.width + 0.1
               and (m.width > n.width + 0.1 or j < i) for j, m in enumerate(p.notes)): continue
        kind = 'FLK' if n.flick else crit_trace if n.crit else trace
        if kind != 'FLK' and w > 2 and any(m is not n and m.trace and over(m.cell - 2, m.width + 4, n.cell, n.width) and 0 < abs(c.seconds(m.tick) - c.seconds(n.tick)) < RUN_SECONDS for m in p.notes): kind = 'FLK'
        if kind == 'CHR' and w <= 2: kind = 'TAP'   # a run of one-lane ones
        c.notes.append(Note(kind, n.tick, cell, w, flick='' if kind != 'FLK' else n.flick if n.flick in ('L', 'R') else 'L' if cell + w / 2 < 8 else 'R'))
        if kind == 'TAP' and n.crit and n.width > 1.5: narrow.add(id(c.notes[-1]))
    last = None
    for n in sorted((n for n in c.notes if n.kind == 'FLK'), key=lambda n: n.tick):
        if last and 0 < c.seconds(n.tick) - c.seconds(last.tick) < FLK_SECONDS and abs(2 * last.cell + last.width - 2 * n.cell - n.width) <= 1: c.notes.remove(n)
        else: last = n
    sweeps(c, narrow)
    starts = [(n.tick, n.cell, n.width, n) for n in c.notes if n.air or n.kind == 'FLK'] + [(l.last, *l.points[-1][1:3], l) for l in flicked]
    lands = [(n.tick, n.cell, n.width, n) for n in c.notes] + [(l.tick, *l.points[0][1:3], l) for l in c.longs]
    left, seen = [], set()
    for g in guides:
        key = tuple((q[0], round(q[1], 1), round(q[2], 1)) for q in g.points)
        if key in seen: continue
        seen.add(key)
        # From a plain TAP, with a plain trace at its end and none on the way: the hand slides along it.
        inside = lambda n: over(n.cell, n.width, *g.at(min(max(n.tick, g.tick), g.last)))
        tail = min((n for n in p.notes if n.trace and not n.flick and abs(n.tick - g.last) <= SLACK and inside(n)), key=lambda n: abs(n.tick - g.last), default=None)
        if tail and any(not n.trace and abs(n.tick - tail.tick) <= SLACK and over(n.cell, n.width, tail.cell, tail.width) for n in p.notes): tail = None   # a TAP's own
        if tail and not any(not n.trace and abs(n.tick - g.tick) <= SLACK and over(n.cell, n.width, *g.points[0][1:3]) for n in p.notes): tail = None   # from a TAP only
        # (Quicker than a sweep step it is a swipe: the TAP and a FLK.)
        if tail and c.seconds(g.last) - c.seconds(g.tick) > SWEEP_SECONDS and not any(n.trace and g.tick + SLACK < n.tick < g.last - SLACK and inside(n) for n in p.notes):
            keys = lambda at: span(*at[1:3])
            s0 = next((n for n in c.notes if n.kind in ('TAP', 'CHR') and not n.air and abs(n.tick - g.tick) <= SLACK and over(n.cell, n.width, *keys(g.points[0]))), None)
            e0 = next((n for n in c.notes if not n.air and n.tick == tail.tick and over(n.cell, n.width, *span(tail.cell, tail.width))), None)
            if s0 and e0 and s0 is not e0:
                pts = [(s0.tick, s0.cell, s0.width, True), *(q for q in path(g)[1:-1] if s0.tick < q[0] < e0.tick), (e0.tick, e0.cell, e0.width, True)]
                c.notes = [n for n in c.notes if n is not s0 and n is not e0]
                still = all(q[1:3] == pts[0][1:3] for q in pts)
                c.longs.append(Long('HLD' if still else 'SLD', [pts[0], pts[-1]] if still else pts))
                continue
        a, b = g.points[0], g.points[-1]
        near = lambda group, at: min((x for x in group if abs(x[0] - at[0]) <= SLACK and over(x[1], x[2], at[1], at[2])), key=lambda x: abs(x[0] - at[0]), default=None)
        # Traces all along it: the hand follows it in the air.
        # Closer than RUN_STEP they are swept on the floor: no line, and all stay.
        marked = [n for n in p.notes if n.trace and g.tick <= n.tick <= g.last and over(n.cell, n.width, *g.at(n.tick))]
        if len(marked) >= 6 and c.seconds(marked[-1].tick) - c.seconds(marked[0].tick) < RUN_STEP * (len(marked) - 1): left.append(g); continue
        # (by most of a key: rounded keys of a note beside it reach into it by up to 2/3 of one)
        along = [n for n in c.notes if n.kind in ('FLK', 'CHR', 'TAP') and not n.air and g.tick - SLACK <= n.tick <= g.last + SLACK
                 and min(n.cell + n.width, sum(g.at(n.tick))) - max(n.cell, g.at(n.tick)[0]) > 0.7]
        follow = len(along) >= 4 and max(q[2] for q in g.points) <= 6 and c.seconds(g.last) - c.seconds(g.tick) < 2.5
        s, e = near(lands if follow else starts, a), near(lands, b)
        if not s or s[3] is (e and e[3]) or not e or c.seconds(e[0]) - c.seconds(s[0]) < LINE_SECONDS or max(q[2] for q in g.points) > 7:
            left.append(g); continue
        if e[2] > 8: e = (e[0], *span(*b[1:3]), e[3])   # over a note of the whole width it stays its own
        pts = [(s[0], s[1], s[2], 5.0, False)]
        last = s[0]
        for t, cell, w, _ in g.points[1:-1]:
            if not pts[-1][0] < t < e[0]: continue
            turn = follow and c.seconds(t) - c.seconds(last) > 0.2 and c.seconds(e[0]) - c.seconds(t) > 0.2
            if turn: last = t
            pts.append((t, *span(cell, w), 5.0, bool(turn)))
        pts.append((e[0], e[1], e[2], 5.0, True))
        middle = s[1] + s[2] / 2
        if all(abs(q[1] + q[2] / 2 - middle) <= 1.5 for q in pts): pts = [pts[0], (e[0], s[1], s[2], 5.0, True)]
        else:   # between its ACTIONs it goes as the guide does
            stops = [q for q in pts if q[4]]; pts = pts[:1]
            for q in stops: pts += [(*x[:3], 5.0, False) for x in bend(pts[-1][:3], q[:3], g)] + [q]
        if follow: c.notes = [n for n in c.notes if n is s[3] or n is e[3] or not any(n is m for m in along)]
        # The hand leaves an ExTAP and comes down on one.
        for note in (s[3], e[3]):
            if isinstance(note, Note): note.kind, note.flick = 'CHR', ''
        s[3].air = ''
        c.lines.append(Line(s[3].kind, pts))
    # The others are drawings: trails on the floor, nothing to judge.
    # A flash (0.06 s) at a node is the tab of a jigsaw piece, and the node says
    # it; one alone is nothing to read. Among longer strokes it is one of them.
    flash = lambda d: c.seconds(d.last) - c.seconds(d.tick) < 0.06
    strokes = [d for d in drawn if not flash(d)]
    tab = lambda d: flash(d) and (not any(x.tick - 48 <= d.last and d.tick <= x.last + 48 for x in strokes)
                                  or any(q[3] and d.tick - 8 <= q[0] <= d.last + 8 for l in c.longs for q in l.points[1:-1]))
    if trails: c.crushes += [z for g in pictures(left, c) for z in trail(g)] + drawing([l for l in drawn if not tab(l)], seconds=c.seconds(48) / 48)
    held_down(c)
    thin_airs(c)
    untangle(c, steps)
    return c.sort(), left


def pictures(guides, c):
    """The guides worth drawing. One that starts on a note only leads a hand on
    from it: as a trail it is a grey stroke after a note that means nothing,
    and the game's charts have none. It stays as part of a picture: beside one
    that starts on nothing."""
    led = lambda g: any(abs(h[0] - g.tick) <= SLACK and over(h[1], h[2], *g.points[0][1:3]) for h in c.heads())
    shown = [g for g in guides if not covered(g, c)]
    free = [g for g in shown if not led(g)]
    beside = lambda g: any(abs(f.tick - g.tick) <= SLACK and over(f.points[0][1] - 1, f.points[0][2] + 2, *g.points[0][1:3]) for f in free)
    return [g for g in shown if any(g is f for f in free) or beside(g)]


def covered(g, c):
    """Not worth drawing: along a long note, beside an AIR line from its note,
    too short to see, or with more to play under it than a hand or two."""
    if any(abs(l.points[0][0] - g.tick) <= SLACK and over(l.points[0][1], l.points[0][2], *g.points[0][1:3]) for l in c.lines): return True
    if g.last - g.tick < 16: return True
    if sum(g.tick + SLACK < h[0] < g.last - SLACK for h in c.heads()) > 2: return True
    ts = [g.tick + (g.last - g.tick) * k / 4 for k in range(5)]
    return sum(any(l.tick - SLACK <= t <= l.last + SLACK and over(*l.at(min(max(t, l.tick), l.last)), *g.at(t)) for l in c.longs) for t in ts) >= 3


def trail(g, height=1.0, color=None):
    """A guide as the game's charts draw: AIR CRUSH trails, which are thin lines
    (a quarter of a key shows, whatever the record's width); a wide one by its
    two edges. Never green, which reads as AIR."""
    color = color or ('YEL' if g.ex else 'GRY')
    pts = path(g)
    out = []
    for a, b in zip(pts, pts[1:]):
        if b[0] <= a[0]: continue
        wide = max(a[2], b[2]) >= 4
        for side in (0, 1) if wide else (0.5,):
            at = lambda q: round(q[1] + (q[2] - 1) * side, 3)
            out.append(Crush(a[0], at(a), 1, height, b[0] - a[0], at(b), 1, height, 0, color))
    return out


def stroke(t, x, t2, x2, color='BLK', height=1.0):
    """A line from x to x2, places on the keys (16 is the right edge), going on
    from t to t2; across the field at one time if they are the same."""
    # A trail is flat and broad across the field: one that runs across would be
    # a hair, so it lies along it (AxisZ) when it goes more than a key a tick.
    across = abs(x2 - x) > max(0.3, abs(t2 - t))
    return Crush(t, *line_at(x), height, max(1, t2 - t), *line_at(x2), height, 0, color, 'AxisZ' if across else 'DEF')


def line_at(x): return (round(min(15.0, max(0, x - 0.5)), 3), 1)


def mark(l, seconds=None):
    """A drawing on a long note, in black, as the game's charts draw on a HOLD.
    PJSK's strokes are broad, a trail is a thin line: so each stroke is the line
    down its middle, along the field or across it, whichever way it is longer.
    One broad both ways is its outline. seconds: of a tick."""
    seconds = seconds or 240 / RES / 180
    inset = 2 / 3   # half a lane: where the middle of a narrow stroke is
    across, along = [], []
    for k, (p, q) in enumerate(zip(l.points, l.points[1:])):
        if q[0] <= p[0]: continue
        tall, wide = (q[0] - p[0]) * seconds, (p[2] + q[2]) / 2
        eased = k < len(l.ease) and l.ease[k] in (1, 2) and p[1:3] != q[1:3]
        parts = max(1, min(6, (q[0] - p[0]) // 3)) if eased else 1
        ts = [p[0] + round((q[0] - p[0]) * n / parts) for n in range(parts + 1)]
        at = lambda t: p[1:3] if t == p[0] else q[1:3] if t == q[0] else l.at(t)
        if wide < 3.5 and (tall > THIN or wide < 1.5):
            along += [[a, at(a)[0] + at(a)[1] / 2, b, at(b)[0] + at(b)[1] / 2] for a, b in zip(ts, ts[1:])]
        elif tall <= THIN:
            t = round((p[0] + q[0]) / 2); c, w = l.at(t) if q[0] - p[0] > 1 else p[1:3]
            across.append((t, c + inset, c + w - inset, p[0], q[0]))
        else:
            for side in (0, 1):
                edge = lambda t: at(t)[0] + (at(t)[1] - inset if side else inset)
                along += [[a, edge(a), b, edge(b)] for a, b in zip(ts, ts[1:])]
            for t, (_, c, w, _) in ((p[0], p), (q[0], q)): across.append((t, c + inset, c + w - inset, t, t))
    return along, across


def drawing(longs, color='BLK', seconds=None):
    """The trails of strokes that make a picture together: lines along the field
    go on to the middle of the strokes across that they touch."""
    along, across = [], []
    for l in longs:
        a, b = mark(l, seconds); along += a; across += b
    for s in along:
        for t, x, x2, lo, hi in across:
            if abs(s[0] - hi) <= 2 or lo <= s[0] <= hi:
                if x - 0.8 <= s[1] <= x2 + 0.8 and t < s[2]: s[0] = t
            if abs(s[2] - lo) <= 2 or lo <= s[2] <= hi:
                if x - 0.8 <= s[3] <= x2 + 0.8 and t > s[0]: s[2] = t
    out = [stroke(a, x, b, y, color) for a, x, b, y in along if b > a]
    last = []   # one a hair above another is the same
    for t, x, x2, _, _ in sorted(across):
        if x2 - x <= 0.3 or any(t - u <= 4 and abs(x - y) < 0.8 and abs(x2 - y2) < 0.8 for u, y, y2 in last): continue
        last.append((t, x, x2)); out.append(stroke(t, x, t, x2, color))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('source'); ap.add_argument('out')
    ap.add_argument('--music', type=int, default=0); ap.add_argument('--creator', default=''); ap.add_argument('--level', type=float, default=0)
    ap.add_argument('--hxd', action='store_true', help='critical holds start with an ExTAP')
    a = ap.parse_args()
    source = load_pjsk(a.source)
    chart, left = draft(source, a.hxd)
    finish(source, chart)
    save_c2s(chart, a.out, a.music, a.creator, a.level)
    print(f'{len(chart.notes)} notes, {len(chart.longs)} long notes, {len(chart.lines)} AIR lines')
    for g in left: print(f'guide drawn only: {g.tick / RES:.3f} .. {g.last / RES:.3f} cells {g.points[0][1]:.1f}+{g.points[0][2]:.1f} -> {g.points[-1][1]:.1f}+{g.points[-1][2]:.1f}')
