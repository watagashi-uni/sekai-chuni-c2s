"""ブリキノダンス MASTER"""
from song import *

e = start()
# m56.625: the centre swipe switches from the left hand to
# the right on the next chord. Give both their original lifts.
e.air(56.625, 7, 'AUL')
# m24.625 and 60.625 repeat with the same hand(s) in 174 ms.
# Keep the later lift only, including the pair outside the ring.

# 4: sustain the central flick over the rest and land on the tap.
e.line(4.5, 7, 5, 7)
# 20 and 36: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((20, 8), (20.25, 0), (20.5, 8), (36, 0), (36.25, 8), (36.5, 0)):
    e.line(m, x, m+0.25, x)
# 44: open out from the paired slide releases to the next chord.
e.line(44.75, 0, 45, 0)
e.line(44.75, 8, 45, 12)
save(e, 38, 30)
