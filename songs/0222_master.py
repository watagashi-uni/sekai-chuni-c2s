"""ピアノ×フォルテ×スキャンダル MASTER"""
from song import *

e = start()
# m8-20 and 65: keep the separate short diagonals and
# start the zigzag on the new head at m10.375. Preserve
# the piano taps and the original sharp turns on the right.

# 1 and 66: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1.25, 8, 12), (66.625, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 12: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(12.375, 0, 12.625, 0)
# 63: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(63.625, 3, 63+5/6)
e.line(63.625, 9, 63+5/6, 8)
# 71: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(71.4375, 11, 71.75, 12)
save(e, 222, 30)
