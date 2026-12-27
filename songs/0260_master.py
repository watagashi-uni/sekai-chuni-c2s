"""ラブカ？ MASTER"""
from song import *
e = start()
# 2: a swung pickup falls under the curve only 97 ms after it.
e.kind(2.75, 5, 'CHR')
# 6: both hands move one group left after the paired up. At 20
# and 24 the off hand follows the arc back out to its own edge.
e.kind(6.25, 12, 'CHR')
e.line(6.25, 5, 6.5, 0)
e.line(6.25, 12, 6.5, 7)
e.line(20.4375, 7, 20.625, 12)
e.line(24.4375, 5, 24.625, 0)

# 18: the middle flick starts a left-right-left. 43: both pairs
# of the descending ups have room for a second lift.
e.air(18.125, 5, 'AUL')
e.air(43.5, 12)
e.air(43.75, 4)

# 47-48: between widening ups the taps alternate right and left.
# Each side can take its tap and the next up, then rest as the
# other side echoes it. Only the full-field last up is sustained.
for m, x in ((47.5, 5), (47.625, 4), (47.75, 3), (47.875, 1)):
    e.air(m, x)
e.line(48, 8, 48.375)

# 7: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(7, 0, 7.25)
e.line(7, 8, 7.25, 12)
# 32-37: sustain the flicks over the ground notes on the other side.
# Land on the next tap for that hand.
for m, x in ((32.625, 0), (33.625, 12), (36.625, 12), (37.625, 0)):
    e.line(m, x, m+0.1875, x)
save(e, 260, 29)
