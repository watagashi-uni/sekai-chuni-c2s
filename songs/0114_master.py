"""裏表ラバーズ MASTER"""
from song import *

e = start()
# m30.5: left, right, then an up in the middle. The left hand
# takes the centre 377 ms after the first flick. Restore the right.
e.air(30.625, 12, 'AUR')
# m16, 49, 58: the outgoing hand lifts as the other starts.
# Keep each pair of strokes and the taps between them.

# 7-9 and 31-33: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((7.75, 12, 12), (8.75, 0, 0), (9.75, 12, 12), (31.75, 12, 12), (32.75, 0, 0),
                (33.75, 12, 13)):
    e.line(m, x, m+0.25, y)
# 38: open out from the paired hold releases to the next chord.
e.line(38.75, 4, 39, 0)
e.line(38.75, 8, 39, 12)
# 40: carry both flicks to the left in parallel across the rest.
e.line(40.75, 1, 41, 0)
e.line(40.75, 9, 41, 7)
# 60: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(60.75, 13, 61, 13)
# 62: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((62, 8, 12), (62.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 62: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(62.75, 0, 63)
e.line(62.75, 8, 63, 8)
save(e, 114, 30)
