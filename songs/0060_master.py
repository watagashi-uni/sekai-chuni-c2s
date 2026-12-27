"""悔やむと書いてミライ MASTER"""
from song import *
e = start()
# m14.75. The two centre flicks are 155 ms apart but go
# right then left, with a free hand for each.
# m63.875 and 67.875. Keep every turn of the edge sawteeth.
# The opposite hand takes the flick and the inside taps.

# 49 and 59: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((49.375, 0, 3), (59.75, 0, 0)):
    e.line(m, x, m+0.375, y)
# 57: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(57.375, 0, 57.625)
e.line(57.375, 12, 57.625, 12)
# 67: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(67.875, 12, 68.125, 12)
# 71: carry the right flick outwards to the next tap.
e.line(71.25, 8, 71.5, 13)
save(e, 60, 31)
