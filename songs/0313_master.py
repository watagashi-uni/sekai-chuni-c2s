"""FREELY TOMORROW MASTER"""
from song import *
e = start()
# 3-8 and 43-48: follow the hand that leaves the curve, not
# the next slide starting on its other side. The later pair
# returns a 32nd earlier for the two syncopated taps.
for m, x, y in ((3, 5, 11), (43, 0, 0)):
    e.long(m+.1875, y).ex = True
    e.line(m, x, m+.1875, y)
for m, x, y in ((3, 5, 0), (4, 5, 12), (7, 11, 9), (8, 0, 3),
                (43, 5, 12), (44, 5, 0), (47, 0, 5), (48, 11, 7)):
    e.line(m+.1875, x, m+(.375 if m < 47 else 11/32), y)

# 58 and 70: only the second pair of releases has a long rest.
# Land on the outside tap and the new slide, mirrored on repeat.
for m, tap, head in ((58.25, 0, 7), (70.25, 12, 5)):
    e.long(m+.25, head).ex = True
    e.line(m, tap, m+.25, tap)
    e.line(m, head, m+.25, head)

# 35, 36 and 37: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((35.25, 12, 12), (36.25, 0, 0), (37.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 37: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(37.75, 0, 38, 0)
# 38: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(38.25, 12, 38.375, 12)
# 72: carry the right flick inwards to the next tap.
e.line(72, 11, 72.125, 8)
# 72: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(72.25, 0, 72.375, 5)
save(e, 313, 29)
