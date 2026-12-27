"""夜に駆ける MASTER"""
from song import *

e = start()
# m3-4: keep the two separate heads in each narrow diagonal.
# m50: right, left, right. The full-width accent can be taken
# with the left, so keep the right up immediately before it.
e.air(50.375, 12, 'AIR')
# m64: lift on the first and third left beats and answer on
# the right half of the final full-width chord.
e.air(64, 1, 'AIR')

# 9-13 and 70-71: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9, 0, 5), (13, 8, 8), (70, 0, 5), (71, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 36: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(36.125, 0, 36.375)
e.line(36.125, 11, 36.375, 11)
# 56: carry the right slide release straight up to the next tap.
e.line(56.5, 13, 56.75, 11)
# 60: sustain the central slide release over the rest and land on the
# tap.
e.line(60.5, 5, 60.75, 5)

# 40.75: lift twice in the middle with the left taking the intervening
# tap. At 64 the singles move right, leaving the left free for the
# widening ups, 231 ms apart.
e.air(40.75, 4)
e.air(64.125, 0)
save(e, 139, 30)
