"""アトラクトライト MASTER"""
from song import *

e = start()
# m30-33: the vibrating right slide ends in an outward lift.
# The next arc starts on the left beside a real centre tap.
# m90-91.5: keep both changing widths through the exchange,
# then lift outwards. The heads and the two tails stay distinct.
# m110-112.75: follow the left waves through the sharp returns.

# 27 and 87: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((27.125, 5, 5), (27.125, 8, 12), (87.625, 0, 0), (87.625, 8, 11)):
    e.line(m, x, m+0.25, y)
# 78 and 84: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m, x, y in ((78, 12, 9), (84, 11, 12)):
    e.line(m, x, m+0.25, y)
# 79: carry the right flick straight up to the next tap.
e.line(79.375, 8, 79.625, 8)
# 85: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(85.875, 0, 86.125, 1)
# 88: hold both lifts up to the next chord.
e.line(88.875, 0, 89.25, 0)
e.line(88.875, 11, 89.25, 11)
# 108: keep the right hand up from the flick to the next slide while
# the left takes the intervening tap.
e.line(108.5, 12, 108.75, 12)
save(e, 321, 30)
