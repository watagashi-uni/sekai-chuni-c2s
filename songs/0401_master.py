"""まにまに MASTER"""
from song import *
from draft import trail
e = start()
# 9-10: the left hand follows all eight traces while the
# right stays on its taper. Mark the sharp turns in the floor.
e.c.lines.clear()
e.cut(9, 0)
e.cut(10.25, 5)
e.glide(3, (9, 0), (9.1875, 3), (9.375, 5), (9.5, 0),
        (9.625, 5), (9.75, 0), (9.875, 5), (10.125, 0), (10.25, 5))
# 12 and 20: the serrated guide has no trace hits. Keep the
# lightning between the accent and the two ups as a drawing.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(12.75), e.t(20.75)):
        e.c.crushes.extend(trail(g))

# 3: return right first. 10: rise from the shorter left arc.
for x, b, y in ((0, 4.25, 4), (12, 4.125, 8)):
    e.kind(3.875, x, 'CHR')
    e.line(3.875, x, b, y)
e.line(10.75, 5, 11, 0)
# 29-31: carry the free arm over the other hand's curve.
for m, x, b, y in ((29.25, 4, 29.75, 4), (30.75, 0, 31, 5), (31.25, 8, 31.5, 5)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)

# 48 and 64: the raised hand takes the next moving strip.
# Guard the separate taps 86 ms off the returning tips.
for m, x, y in ((48.75, 12, 7), (64.75, 0, 0)):
    e.long(m+.25, y).ex = True
    e.line(m, x, m+.25, y)
e.kind(50.3125, 12, 'CHR')
e.kind(66.3125, 0, 'CHR')

# 26: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(26.75, 0, 27, 5)
# 28 and 30: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28.75, 12, 8), (30.25, 0, 0)):
    e.line(m, x, m+0.5, y)
# 55 and 71: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((55, 0), (71, 12)):
    e.line(m, x, m+0.25, x)
# 55, 56 and 58: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x in ((55.5, 12), (56, 0), (56.5, 12), (58, 0), (58.25, 12)):
    e.line(m, x, m+0.25, x)
# 71, 72 and 74: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x in ((71.5, 0), (72, 12), (72.5, 0), (74, 12), (74.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 401, 29)
