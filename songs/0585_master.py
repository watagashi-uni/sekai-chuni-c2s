"""ペンタトニック MASTER"""
from song import *
from draft import trail
e = start()

# 1: the right edge is already stationary under the traces.
e.drop(1.6875, 12)
# 7-8: lift to the middle pickup. Carry that one hit through
# every flash during the jump, ending on the real up flick.
e.kind(7, 8, 'CHR')
e.line(7, 8, 7.375, 3)
e.cut(8, 7)
e.long(8, 7).air = 'AIR'
# 9: the narrow branch starts on a trace in the held centre
# and stays there until it swings out. Start both paths together
# on the original gold head to avoid a pickup under the finger.
r = e.long(9.25, 7)
centre = e.long(9, 7)
centre.points[:1] = [(e.t(9), 6, 2, True), (e.t(9) + 2, *centre.at(e.t(9) + 2), False)]
r.points[:0] = [(e.t(9), 8, 2, True), (e.t(9) + 2, 7, 2, False)]
r.ex = centre.ex = True

# 14: the widening fan consists of independent gold strikes
# over the first strip. Draw the unjudged layers as outlines.
# The final lift belongs to the full-width hit at 14.5.
for g in e.source.longs:
    if g.kind == 'SLD' and g.tick/384 in (14.125, 14.25, 14.375, 58):
        if g.head: continue
        e.drop(g.tick/384, 1)
        e.c.crushes.extend(trail(g))
e.cut(14.5, 7)
e.long(14.5, 1).ex = True

# 15, 28-29 and 46-47: the small gold traces are right
# on the held edge, four ticks after the tip. Keep one
# release, with no separate gold press on the moving finger.
for p in e.source.notes:
    if not p.trace or not p.crit or p.tick//384 not in (15, 28, 29, 46, 47): continue
    for l in e.c.longs:
        if l.last == p.tick - 4 and min(l.points[-1][1] + l.points[-1][2],
                                         p.cell + p.width) > max(l.points[-1][1], p.cell):
            e.cut(p.tick/384, round(p.cell) + 1)
            l.points[-1] = (p.tick, *l.points[-1][1:])
            break

# 30-32: the zero-length side flicks belong to the preceding
# tips. The two trace heads at 31.78125 and 32.78125 repeat
# the held centre exactly. Sweep across that hand without
# adding two more held fingers on the same route.
for m, x, side in ((30.25, 1, 'AUL'), (30.5, 11, 'AUR')):
    e.long(m, x, end=True).air = side
e.long(30.75, 12).ex = True
l = e.long(30.5, 1)
for m in (31.78125, 32.78125):
    e.drop(m, 7)
    l.points.append((e.t(m), 5, 6, True))
l.points.sort()
for n in e.c.notes:
    if n.tick//384 in (31, 32) and n.tick%96 != 0:
        n.kind, n.flick = 'FLK', 'R' if n.tick//384 == 31 else 'L'
e.air(34.125, 7, 'AUR')

# 23-24, 38-41, 46-47 and 59: the returning taps lie just beyond a moving
# tip. Keep the independent hits as gold.
for m, k in ((23.25, 6), (23.75, 4), (24.25, 6),
             (38.25, 1), (38.75, 1), (39.25, 10),
             (39.75, 10), (41.25, 10), (41.75, 10), (46.25, 10), (47.25, 10), (59.3125, 1)):
    e.kind(m, k, 'CHR')

# 44.75: give the left hand the free half of the step
# as the right curve returns to the middle, then let both
# paths expand to the original width immediately.
for m, x in ((44.5, 8), (44.75, 5)):
    l = e.long(m, 7)
    t = e.t(44.75)
    i = next(i for i, q in enumerate(l.points) if q[0] == t)
    l.points[i:i+1] = [(t, x, 3, True), (t + 2, *l.at(t + 2), False)]

# 48: the wide pickups start the two headless holds. Keep
# the free hand on the exposed side for the next three hits.
for m, k in ((48, 12), (48.5, 1)):
    e.cut(m, k)
    e.long(m, k).ex = True
# 51: the inside keys of each hit already cover the trace
# 23 ms later. Hold through it beside the opposite lift.
for i, x in enumerate((0, 9, 0, 9)):
    m = 51 + i/8
    n = e.note(m, x)
    e.cut(m + 1/64, 4 if x == 0 else 8)
    e.cut(m, x)
    e.hold(m, m + 1/64, x, 7, ex=n.kind == 'CHR')
e.cut(51.5, 1)
l = e.long(51 + 33/64, 5)
l.kind, l.ex = 'SLD', True
l.points.insert(0, (e.t(51.5), 0, 7, True))

# 53: both hands lift to the first pair. 54-57: the layered
# strokes start at the original gold hits and end one by
# one, while the longer strip stays down. Keep each curve.
for base, k, side in ((54, 1, 'AUL'), (56, 12, 'AUR')):
    for i in range(5):
        m = base + i/4
        e.cut(m, k)
        l = e.long(m, k)
        l.ex = True
        if i: l.air = side
for k, x in ((5, 1), (10, 12)): e.line(53.5, k, 54, x)
e.long(54, 12).ex = True

# 58-59: the other unjudged layers are already outlines.
# Give each genuine hold the strike that was on its head.
e.cut(59, 1)
e.long(59, 1).ex = True
e.cut(59.5, 8)
# 59.625: flick outward from the held right tip and the
# simultaneous left pickup. Both start from the centre.
for k, way in ((1, 'L'), (11, 'R')):
    n = e.note(59.625 + 1/64, k)
    n.kind, n.flick = 'FLK', way

# 12: hold both slide releases up to the next chord.
e.line(12.75, 0, 13, 0)
e.line(12.75, 8, 13, 9)
# 13 and 51: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x in ((13.375, 11), (51.5, 9)):
    e.line(m, x, m+0.25, x)
# 35: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((35, 0), (35.25, 11)):
    e.line(m, x, m+0.25, x)
# 40: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(40, 0, 40.1875, 3)
# 40: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(40.5, 0, 40.6875, 3)
# 45: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(45, 0, 45.1875)
e.line(45, 9, 45.1875, 9)
# 47: both hands rise on the chord. Land the right on the hold and let
# the left finish in the air.
e.line(47.75, 0, 48)
e.line(47.75, 9, 48, 9)
save(e, 585, 30)
