"""ロキ MASTER"""
from song import *
e = start()
# 24-25: the double up repeats a step to the left after 200 ms.
# Both hands are free after the zigzags. Keep both original pairs.
e.air(24.875, 12)

# 51: the intervening tap is on the right. Keep both left flicks.
e.air(51.75, 1, 'AUL')

# 11: carry the right hold release outwards to the next tap.
e.line(11.875, 8, 12.125, 13)
# 32: hold both slide releases up to the next chord.
e.line(32, 0, 32.25, 0)
e.line(32, 8, 32.25, 12)
# 54: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(54.75, 1, 54.9375)
e.line(54.75, 9, 54.9375, 12)
save(e, 2, 29)
