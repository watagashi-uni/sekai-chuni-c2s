"""ラストスコア MASTER"""
from song import *

e = start()
# m37-38: preserve the alternating narrow pulses and the last pair.
# m52: four ups on the right move out while the left keeps the
# in-between taps. Lift on the second and fourth, 448 ms apart.
e.air(52 + 9/16, 9, 'AIR')

# 26 and 59: hold both flicks up to the next chord.
for m in (26, 59.5):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 12, m+0.25, 12)
# 57: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(57.25, 0, 57.75)
e.line(57.25, 8, 57.75, 12)
# 67: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(67.5, 0, 67.875, 4)
e.line(67.5, 12, 67.875)
save(e, 197, 30)
