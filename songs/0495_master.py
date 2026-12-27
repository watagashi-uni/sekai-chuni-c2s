"""スーパーヒーロー MASTER"""
from song import *
from draft import path, trail
e = start()
# 1-8: the floor guides travel 5-6 panels over 227 ms.
# Keep every separate attack and rest, with a relay on
# the straight edge. The opposite holds and lifts stay.
e.clear(1, 9, ('FLK',))
for g in e.source.longs:
    if g.kind != 'GUIDE' or not e.t(1) <= g.tick < e.t(9):
        continue
    a, b = path(g)
    m, x, y = g.tick/384, a[1], b[1]
    mid = (x+y)//2
    e.cut(m, x)
    e.slide((m, x, 4), (m+.125*(mid-x)/(y-x), mid, 4), (m+.125, y, 4))

# 10, 15, 18 and 23: carry the hand over its rest.
for m, x, y in ((10.75, 0, 0), (15.625, 7, 8), (18.75, 4, 0),
                (18.75, 8, 8), (23.625, 5, 5)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
e.long(19, 0).ex = True

# 21: split the common attack and give the real middle
# strike to the left hand after its short outward curve.
# 46: the arms fan out from a single full-width strike.
for arm in e.c.longs:
    if arm.tick not in (e.t(21), e.t(46.25)):
        continue
    w = 3 if arm.tick == e.t(21) else 8
    x = 8-w if arm.points[1][1]+arm.points[1][2]/2 < 8 else 8
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
e.place(21.25, 4, 4, 3)
# 23: the other hand starts the second diagonal.
arm = e.long(23.25, 0)
arm.points[-1] = (arm.last, 4, 3, True)

# 28: the three taps start the short silent holds. The small
# expanding and contracting shapes inside have no input.
for m, x in ((28, 5), (28.25, 0), (28.5, 5)):
    e.cut(m, x)
for g in e.source.longs:
    if g.kind == 'SLD' and not g.head and not g.end and e.t(28) < g.tick < e.t(29):
        e.c.crushes.extend(trail(g, color='BLK'))

# 41-42: taper from the right strike to the real up while
# the left hand starts the long curve. The strike at 43.75
# is on its exposed side. Alternate the last two ups.
e.cut(41.375, 8)
e.cut(42, 7)
e.slide((41.375, 8, 8), (41.6875, 8, 5), (42, 7, 2), ex=True, air='AIR')
e.place(43.75, 4, 12, 4)
e.air(45.75, 4)
e.air(45.875, 3)

# 58-61: the outer up is already on a tip. The short guides
# travel once and wait on the same keys. Keep the stationary
# spans, letting the second hand enter the next long curve
# from the real tap as its partner leaves the previous tip.
e.clear(58, 61.25, ('FLK',))
e.long(58, 12, end=True).air = 'AIR'
e.c.crushes.clear()
for m, x, y in ((58.375, 1, 7), (59, 7, 12), (59.375, 8, 13),
                (60, 0, 5), (60.375, 1, 7), (61, 7, 12)):
    e.cut(m, x)
    e.slide((m, x, 3), (m+1/16, y, 3), (m+3/16, y, 3))
for m, x, y, u, v in ((58.75, 13, 8, 5, 0), (59.75, 5, 0, 13, 8),
                       (60.75, 13, 8, 5, 0)):
    arm = e.long(m, x, end=True)
    arm.kind = 'SLD'
    arm.points.extend([(e.t(m+.05), x-2, 3, True), (e.t(m+.125), y, 3, True)])
    e.cut(m, u)
    arm = e.long(m+.125, v)
    arm.points[:0] = [(e.t(m), u, 3, True), (e.t(m+.05), u-2, 3, True)]

# 9 and 12: carry the right-hand flicks to the next slides while the
# left hand takes the ground notes.
for m, x, y in ((9.75, 12, 9), (12.75, 12, 11)):
    e.line(m, x, m+0.25, y)
# 11, 54 and 55: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((11.75, 0, 4), (54.5, 9, 8), (54.75, 1, 1), (55, 9, 8), (55.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 13: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(13.75, 0, 13.9375, 4)
# 14: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(14.75, 12, 15.0625, 11)
# 47: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(47.375, 0, 47.75, 0)
e.line(47.375, 8, 47.75)
save(e, 495, 29)
