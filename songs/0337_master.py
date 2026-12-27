"""METEOR MASTER"""
from song import *

e = start()
# m29-31: the strips touch at the middle divider, but the
# staircase and the stationary hand exchange sides twice.
# m84.875: keep both pulsing inner edges and both outward lifts.
# m87.4375: the right hand restarts after the sixteenth rest.
# Keep all three left taps around the second head.

# m73: carry the up at the end of the widening slide into
# the first empty bar. Leave the following two bars quiet.
e.line(73, 8, 74)

# 9: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(9, 0, 9.25, 0)
# 32: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(32.5, 0, 32.6875, 4)
e.line(32.5, 12, 32.6875)
# 33 and 34: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((33, 11, 12), (34, 0, 0)):
    e.line(m, x, m+0.25, y)
# 57: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(57, 0, 57.25, 4)
# 66-70: bring each raised hand back on its next tap after the gap.
for m, x, y in ((66.5, 8, 13), (68.5, 0, 0), (69.5, 0, 3), (70.5, 5, 0)):
    e.line(m, x, m+0.25, y)
# 67 and 71: alternate the hold releases over the rests, starting on
# the left.
for m, x, y in ((67.5, 5, 3), (71.5, 8, 11)):
    e.line(m, x, m+0.25, y)
save(e, 337, 30)
