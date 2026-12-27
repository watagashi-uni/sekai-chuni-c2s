"""夜咄ディセイブ MASTER"""
from song import *

e = start()
# m51.6875-52.3125: mirrored pairs of chords. The centre
# swipe in the second pair is still the left hand, just 231 ms
# after the outside one. Match the right pair: lift on the second.
e.air(52.1875, 1, '')
# m53.5: keep all 50 points of the flashing wedge. Keep the
# distinct heads on neighbouring keys at m56.75 and m67-68.

# 8 and 10: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8.25, 3, 4), (10.25, 9, 8)):
    e.line(m, x, m+0.3125, y)
# 22: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(22.25, 8, 22.4375, 12)
# 24, 26 and 28: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((24.25, 12), (26.25, 0), (28.25, 12)):
    e.line(m, x, m+0.1875, x)
# 28 and 30: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((28.6875, 0, 0), (28.6875, 8, None), (30.6875, 4, None), (30.6875, 12, 12)):
    e.line(m, x, m+0.1875, y)
# 61: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(61.4375, 12, 61.625, 12)
# 61: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(61.9375, 0, 62.125, 3)
# 62: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(62.5, 0, 63)
e.line(62.5, 11, 63, 12)
save(e, 81, 30)
