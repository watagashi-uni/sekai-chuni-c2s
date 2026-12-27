"""番凩 MASTER"""
from song import *
e = start()
# m2.625: follow the guide on the floor from the non-flick head.
e.ground()

# m22.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.75, 0, 22.875)
e.line(22.75, 12, 22.875, 8)
e.line(50.25, 5, 50.5, 0)
e.line(50.25, 8, 50.5, 12)

# 6 and 8: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((6.5, 0), (8.5, 12)):
    e.line(m, x, m+0.25, x)
# 17-25: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((17, 12, 12), (18, 0, 0), (19, 12, 12), (20, 0, 0), (21, 11, 12), (25, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 20: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(20.875, 0, 21, 0)
# 33, 37 and 41: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((33, 0, 0), (37, 11, 12), (41, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 54: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(54.5, 0, 54.875, 5)
save(e, 403, 27)
