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
save(e, 313, 29)
