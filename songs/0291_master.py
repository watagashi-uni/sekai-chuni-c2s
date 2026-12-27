"""フェレス MASTER"""
from song import *

e = start()
# m56 and 90: seven broad flicks walk across the middle
# and back. Follow the alternating directions, one hand each
# way. Each hand has 364 ms before its next lift.
for m, pattern in ((56, 'RLRLRLR'), (90, 'LRLRLRL')):
    for i, side in enumerate(pattern):
        e.air(m + i/6, 8 if side == 'R' else 7, 'AU' + side)

# 14: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(14.25, 0, 14.5)
e.line(14.25, 8, 14.5, 12)
# 42, 43, 110 and 120: alternate the flicks, starting on the right.
# Leave the long notes to the opposite hand.
for m, x, y in ((42, 11, 11), (43, 0, 0), (110+11/12, 11, 11), (120, 0, 4)):
    e.line(m, x, m+0.25, y)
# 58: carry the left flick outwards to the next tap.
e.line(58, 0, 58.25, 0)
# 66 and 70: keep both hands up from the releases to the next pair of
# hits.
for m, x in ((66+5/12, 0), (66+5/12, 11), (70+5/12, 0), (70+5/12, 12)):
    e.line(m, x, m+1/3, x)
# 67 and 71: hold both releases through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((67+1/6, 0, 0), (67+1/6, 11, None), (71+1/6, 0, None), (71+1/6, 12, 8)):
    e.line(m, x, m+0.25, y)
# 121: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(121, 12, 121.25, 8)
save(e, 291, 30)
