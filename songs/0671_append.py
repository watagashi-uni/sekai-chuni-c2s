"""怪獣になりたい APPEND"""
from song import *
e = start()
T = e.t


def heads(m):
    return [l for l in e.c.longs if abs(l.tick - T(m)) <= 2]


def notes(m, m2=None, kinds=('TAP', 'CHR', 'FLK')):
    a, b = T(m) - 2, T(m if m2 is None else m2) + 2
    return [n for n in e.c.notes if a <= n.tick <= b and n.kind in kinds]


def cut_all(m, m2=None, kinds=('TAP', 'CHR', 'FLK')):
    gone = notes(m, m2, kinds)
    e.c.notes = [n for n in e.c.notes if not any(n is g for g in gone)]


# 2, 4: a full-width tap and two full-width slides without heads under it, one running to each edge.
# The tap is their heads, a half each, so that two heads are not on top of each other.
for m in (2, 4):
    cut_all(m)
    for l in heads(m):
        c, w = l.at(l.tick + 192); left = c + w / 2 < 8
        l.points = [(t, c, w, s) if t > l.tick + 192 else (t, c, min(c + w, 8) - c, s) if left else (t, max(c, 8), c + w - max(c, 8), s)
                    for t, c, w, s in l.points]

# 28.375, 32.375: a short hold drawn on top of a longer one on the same keys: one hold.
for m, key in ((28.4375, 14), (32.4375, 2)): e.drop(m, key, end=True)
# 45: a key a lane wide walks 1.3 keys a step. Rounded one by one, two of them share keys; laid edge to
# edge instead (as draft.py's tiles() lays stairs): 0-1 1-3 3-4 4-5 5-7 7-8 8-9 9-11.
walk = ((45, 0), (45.125, 0), (45.25, 2), (45.375, 4), (45.5, 4), (45.625, 6), (45.75, 8), (45.875, 10))
for (m, key), (cell, w) in zip(walk, ((0, 1), (1, 2), (3, 1), (4, 1), (5, 2), (7, 1), (8, 1), (9, 2))): e.place(m, key, cell, w)

# 56: four slides a quarter of the field wide that swap places every few ticks (a glitch): the four
# together are the whole field under two flat hands. Held still where they start, all lifted at 57.
for l in heads(56): l.kind, l.points = 'HLD', [l.points[0], (l.last, *l.points[0][1:3], True)]
# 58, 60: a full-width slide that leaps about every few ticks, with critical traces all over the
# field: the same two flat hands. One full-width HOLD up to the flick; the traces are under it.
for m in (58, 60):
    l = e.long(m, 8); l.kind, l.points, l.ex = 'HLD', [(T(m), 0, 16, True), (T(m + .5), 0, 16, True)], True
    cut_all(m + .01, m + .5)

# 63.875-64: the hold on the right ends where the middle slide starts: that one 2 keys wide, as its tap was.
l = e.long(64, 8); l.points[0] = (T(64), 7, 2, True)

# 65-69: a full-width critical tap; one half flicks up, the other is the head of a slide that crosses
# to the far side. Then two slides from the near side to the far one, which end in flicks up, and a
# shimmer held on the other half up to the next full-width tap, where that half flicks up. PJSK
# writes the heads as taps on top of headless slides: here the taps are the heads (ExTAPs). The two
# slides on the same keys are one, for one hand; the flicks up off held keys are AIRs on their ends.
for m, flip in ((65, 0), (66, 1), (67, 0), (68, 1)):
    up, on = ((0, 8), (8, 8)) if not flip else ((8, 8), (0, 8))
    cut_all(m)
    if m == 65: e.add('CHR', m, *up, air='AIR')
    else: e.long(m, up[0] + 4, end=True).air = 'AIR'   # the shimmer before it
    e.long(m, on[0] + 4).ex = True
    two = sorted(heads(m + .375), key=lambda l: l.points[-1][1])
    keep = two[0]; e.c.longs.remove(two[1])
    a, b = min(l.points[-1][1] for l in two), max(sum(l.points[-1][1:3]) for l in two)
    keep.points[-1] = (keep.last, a, b - a, True); keep.ex, keep.air = True, 'AIR'
    for n in notes(m + .375):
        if n.cell < on[0] + on[1] and on[0] < n.cell + n.width: e.c.notes.remove(n)
    e.add('CHR', m + .375, *up)
    if m < 68:
        cut_all(m + .75)
        shimmer = heads(m + .75)[0]
        shimmer.kind, shimmer.points, shimmer.ex = 'HLD', [shimmer.points[0], (shimmer.last, *shimmer.points[0][1:3], True)], True

# 74.375-76.75: two slides that glitch over the whole field, then a full-width slam that becomes a
# slide; at 75 its left half flicks up, the right goes on (as two slides on the same keys) into a mass
# in the middle, which leaps to the right edge at 76.33 and ends in flicks up at 76.75.
# Here: the two glitching slides held still until the slam; the slam is the heads of a left hold
# (up at 75) and a right slide over the outline of the mass, a node where each critical trace on it
# was; at 76.33 the critical tap on the right edge is the head of a hold that ends in the flick up,
# and the mass ends under the left hand on the critical trace there. The full-width slams at 75.5, 76
# and 76.19 over the mass stay, as in PJSK: the hand that is not on it, and the outer fingers.
for key in (3, 12): l = e.long(74.375, key); l.kind, l.air, l.points = 'HLD', '', [l.points[0], (T(74.75) - 12, *l.points[0][1:3], True)]
e.drop(74.875, 8); cut_all(74.75)
e.c.crushes = [z for z in e.c.crushes if not T(74.7) <= z.tick <= T(74.9)]
e.hold(74.75, 75, 0, 8, ex=True, air='AIR')
mass = [(75.5, 8, 8, False), (75.9375, 5, 6, False), (76, 3, 10, False), (76.0208, 3, 10), (76.0417, 3, 10), (76.1875, 3, 10, False),
        (76.2083, 3, 10), (76.2292, 3, 10), (76.3125, 4, 8, False), (76.3333, 4, 8)]
e.slide((74.75, 8, 8), *mass, ex=True)
cut_all(76.04); cut_all(76.229); cut_all(76.333)
e.hold(76.3333, 76.75, 12, 4, ex=True, air='AIR')
# 78.5: two full-width slides pinch into the middle, shake there and open again at 79 into a flick up:
# a hand each, its half of the middle, both up at 79.
for l, (cell, mid) in zip(heads(78.5), ((0, 6), (8, 8))):
    l.kind, l.ex, l.air = 'SLD', False, 'AUL' if cell == 0 else 'AUR'
    l.points = [(T(78.5), cell, 8, True), (T(78.5625), mid, 2, False), (T(78.9375), mid, 2, False), (T(79), cell, 8, True)]
# 82: a slam on a full-width slide whose edges quiver: held still.
cut_all(82); l = e.long(82, 8); l.kind, l.points, l.ex = 'HLD', [l.points[0], (l.last, 0, 16, True)], True
# 83-84.75: the same as 75-76.75, but the slam flicks up on the right; the left hand has two slides
# that swap places (held as one). At 84.31 the mass parts to the edges, on two critical taps: heads
# of two holds, up at 84.75 with the two that start at 84.5 between them.
for key in (2, 6): e.drop(83, key)
cut_all(83)
e.add('CHR', 83, 8, 8, air='AIR')
e.slide((83, 0, 8), (83.5, 0, 8, False), (83.9375, 5, 6, False), (84, 3, 10, False), *((84 + i / 64, 3, 10) for i in range(1, 7)), (84.29, 4, 8, False), (84.3125, 4, 8), ex=True)
cut_all(84.3125)
for cell in (0, 12): e.hold(84.3125, 84.75, cell, 4, ex=True, air='AIR')
for key in (5, 10):   # the two between, whose edges quiver over the traces laid on them: held still
    l = e.long(84.5, key); l.kind, l.points = 'HLD', [l.points[0], (l.last, *l.points[0][1:3], True)]

# 98.33-99: holds two lanes or four wide by turns, each after the next: kept side by side (0-3 3-5
# 5-11 11-13 13-16) so that no two after each other share a key, which they do not in PJSK.
for l in e.c.longs:
    if T(98.3) <= l.tick <= T(98.9):
        cell, w = {0: (0, 3), 2: (3, 2), 6: (5, 6), 11: (11, 2), 13: (13, 3)}[l.points[0][1]]
        l.points = [(t, cell, w, s) for t, *_, s in l.points]
        for n in notes(l.tick / 384): e.c.notes.remove(n); l.ex = True   # the critical tap on it is its head
# 99-103: each bar a slam on both halves, the heads of two more slides that all run into the middle
# (one of them shakes from side to side every tick) and stay on the same keys there: eight at the end,
# more than hands. A hand a side holds the middle from 99, on its own half of it, and slams its
# half again at 100, 101 and 102 with its outer fingers; at 103 the hands go apart and up.
for l in [l for l in e.c.longs if T(99.9) <= l.tick <= T(102.9)]: e.c.longs.remove(l)
cut_all(99)
for cell, end, air in ((0, 0, 'AUL'), (8, 9, 'AUR')):
    l = e.long(99, cell + 2)
    mid = 5 if cell == 0 else 8
    l.points = [(T(99), cell, 8, True), (T(100), mid, 3, False), (T(102.875), mid, 3, False), (T(103), end, 7, True)]
    l.ex, l.air = True, air

# 107.75-108: a full-width slide narrows into the middle while critical traces close in from both
# edges onto it and go out again, 1/64 apart, then flick up off both halves. The traces run
# along the slide under the same two flat hands: the slide is them, and its end the flick up. (As
# keys of their own, 1/64 apart, on both sides of a slide both hands hold, they would be a third hand.)
cut_all(107.8, 108.01)
e.long(107.75, 8).air = 'AIR'

# Everywhere: long notes that shake (a key or more to and fro every few ticks) are an effect, not
# a way for a hand: straight on between where the shaking starts and where it stops.
for l in e.c.longs:
    p = l.points
    shaky = []
    for i in range(1, len(p) - 1):
        a, b, d = p[i - 1], p[i], p[i + 1]
        if b[3] or b[0] - a[0] > 24 or d[0] - b[0] > 24: continue
        if any((f(b) - f(a)) * (f(d) - f(b)) < 0 and min(abs(f(b) - f(a)), abs(f(d) - f(b))) > 0.3 for f in (lambda q: q[1], lambda q: q[1] + q[2])): shaky.append(i)
    runs = []
    for i in shaky:
        if runs and i - runs[-1][-1] <= 2: runs[-1].append(i)
        else: runs.append([i])
    gone = {k for r in runs if len(r) >= 2 for k in range(r[0], r[-1] + 1) if not p[k][3]}
    l.points = [q for k, q in enumerate(p) if k not in gone]
    if len(l.points) == 2 and l.points[0][1:3] == l.points[1][1:3]: l.kind = 'HLD'
# Everywhere: PJSK writes many heads as a tap on top of a slide without a head. The tap is the head
# (an ExTAP if critical), as wide as the tap where that is wider, narrowing to the slide at once.
for l in e.c.longs:
    t, a, w = l.points[0][:3]
    for n in [n for n in e.c.notes if n.tick == t and n.kind in ('TAP', 'CHR') and not n.air]:
        if min(n.cell + n.width, a + w) - max(n.cell, a) < 0.5 * min(n.width, w): continue
        e.c.notes.remove(n)
        l.ex = l.ex or n.kind == 'CHR'
        if n.cell < a or n.cell + n.width > a + w:
            l.points[0] = (t, min(n.cell, a), max(n.cell + n.width, a + w) - min(n.cell, a), True)
            if l.points[1][0] > t + 8: l.points.insert(1, (t + 8, a, w, False))
            l.kind = 'SLD'
# Everywhere: flicks up off held keys and off taps that flick up are written in PJSK again as trace
# flicks on top of them, or a few ticks beside them (57, 59, 64.5, 103, 105, 107, 109; 13.33-13.39 a
# wave of them over the ends of the two slides). Those are the same hands going up: the AIRs. As FLKs
# they would ask a hand to rub the floor while it lifts.
for n in [n for n in e.c.notes if n.kind == 'FLK']:
    near = [(l.points[-1][1], l.points[-1][2]) for l in e.c.longs if l.air and abs(l.last - n.tick) <= 8]
    near += [(x.cell, x.width) for x in e.c.notes if x.air and x.kind != 'FLK' and abs(x.tick - n.tick) <= 2]
    if any(min(n.cell + n.width, c + w + 1) - max(n.cell, c - 1) > 0 for c, w in near): e.c.notes.remove(n)
save(e, 671, 38)
