"""Flyway MASTER"""
from song import *
e = start()
# 17, 19 and 21: the pair rises after the opening curves.
# Match the shorter rest between the two longer returns.
e.line(17, 0, 17+5/12, 0)
e.line(17, 11, 17+5/12, 5)
for m, b, y in ((19, 19.25, 7), (21, 21+5/12, 11)):
    e.line(m, 4, b, 0)
    e.line(m, 8, b, y)

# 33, 41, 79 and 87: both arms shift together to a tap and
# a new slide, reversing which hand takes the curve.
for m, x, y, a, b, slide in ((33, 5, 12, 0, 5, 5), (41, 0, 7, 5, 12, 5),
                             (79, 4, 8, 5, 12, 12), (87, 4, 8, 0, 5, 0)):
    e.long(m+.25, slide).ex = True
    e.line(m, x, m+.25, a)
    e.line(m, y, m+.25, b)

# 55 and 59: keep the three distinct middle ups. Only the
# last one hangs before the double arc; return inward at 59.
e.long(56, 12).ex = True
e.line(55.5, 5, 56, 12)
e.line(59, 8, 59.5, 5)

# 51 and 53: alternate the flicks over the rests, starting on the left.
for m, x, y in ((51, 4, 0), (51.5, 8, 12), (53, 4, 0), (53.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 76: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(76, 0, 76.5, 0)
save(e, 310, 29)
