"""悪ノ召使 MASTER"""
from song import *
e = start()

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 17, 5)
e.line(16.75, 7, 17, 12)
e.line(18.75, 0, 19, 0)
e.line(18.75, 12, 19, 7)
e.line(20.75, 0, 21, 0)
e.line(20.75, 12, 21)

# 22: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(22.5, 0, 22.875)
e.line(22.5, 8, 22.875, 8)
# 32: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(32.1875, 12, 32.375, 12)
# 33: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(33.75, 4, 33.875)
e.line(33.75, 8, 33.875, 8)
save(e, 191, 27)
