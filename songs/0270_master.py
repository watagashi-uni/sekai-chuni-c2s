"""泥中に咲く MASTER"""
from song import *
e = start()

# m9.25: carry the lifts across the gap to the next keys.
e.line(9.25, 0, 9.5, 5)
e.line(10.25, 13, 10.5, 8)

# 11: carry both slide releases to the right in parallel across the
# rest.
e.line(11.25, 0, 11.5, 5)
e.line(11.25, 8, 11.5, 13)
# 12: open out from the paired lifts to the next chord.
e.line(12, 5, 12.25, 0)
e.line(12, 8, 12.25, 13)
# 28 and 32: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28.5, 0, 4), (32.5, 8, 8)):
    e.line(m, x, m+0.125, y)
# 40: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(40.5, 8, 40.625, 8)
# 42: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(42.6875, 0, 42.875, 4)
e.line(42.6875, 8, 42.875)
# 44: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(44.5, 0, 44.75, 5)
save(e, 270, 26)
