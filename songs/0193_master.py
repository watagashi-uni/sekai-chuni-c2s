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
save(e, 193, 28)
