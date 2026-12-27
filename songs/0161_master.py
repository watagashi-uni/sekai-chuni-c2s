"""magic number MASTER"""
from song import *

e = start()
# m10, 13, 29, 37 and 39: these are separate strokes with
# a visible 125 ms rest. Keep every original attack. In m29
# and 37 each of the three diagonals starts on its own beat.

# m7.4375: the full-width gold up leaves five sixteenths
# free. Sustain it for three and come down for the next run.
e.line(7.4375, 7, 7.625)

# 12, 14 and 15: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12, 11, 8), (14, 0, 4), (15.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 24 and 32: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((24, 0, 4), (32, 11, 8)):
    e.line(m, x, m+0.125, y)
# 27 and 35: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((27.5, 0, 1), (35.5, 9, 8)):
    e.line(m, x, m+0.125, y)
# 31: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(31.4375, 0, 31.5625)
e.line(31.4375, 11, 31.5625, 11)
# 46: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(46, 0, 46.1875, 5)
# 50: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(50, 0, 50.125, 0)
save(e, 161, 30)
