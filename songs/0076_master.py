"""セカイ MASTER"""
from song import *
e = start()

# m32.1875: carry the lifts across the gap to the next keys.
e.line(32.1875, 12, 32.375, 12)
e.line(32.6875, 0, 32.875, 0)
e.line(40.1875, 0, 40.375, 4)
e.line(40.6875, 12, 40.875, 12)

# 46: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(46, 0, 46.25, 0)
e.line(46, 11, 46.25)
# 46 and 47: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((46.625, 0, 4), (47.125, 11, 8)):
    e.line(m, x, m+0.3125, y)
save(e, 76, 27)
