"""ワールドワイドワンダー MASTER"""
from song import *
e = start()
# 10: the right hand is flicked out on every eighth as it
# moves to the edge, the left one has nothing else to do.
# The draft kept the last of the four.
for m, x in ((10.625, 9), (10.75, 10), (10.875, 12)):
    e.air(m, x, 'AUR')
# 14: six chords swing left and right. The third is flicked
# to the right like the first and the fifth.
for x in (4, 10):
    e.air(14.375, x, 'AUR')

# 30, 38 and 53: both hands go up together over a rest and
# land on the next pair in the same place.
for m in (30.5, 38.5):
    e.line(m, 0, m+.25, 0)
    e.line(m, 12, m+.25, 12)
e.line(53, 0, 53.25, 0)
e.line(53, 8, 53.25, 8)
# 53-54: the last full chord leads up to the small pair in the
# middle, which is flicked up as the end.
e.line(53.875, 0, 54.5, 4)
e.line(53.875, 8, 54.5, 9)

# 28 and 36: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((28.5, 0, 4), (36.5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 34: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(34, 12, 34.25, 12)
# 42: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(42, 0, 42.375, 0)
# 53: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(53.375, 0, 53.625, 4)
e.line(53.375, 12, 53.625)
save(e, 193, 28)
