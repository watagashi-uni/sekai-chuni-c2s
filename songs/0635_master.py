"""ありのままのストーリーを MASTER"""
from song import *
e = start()

# m56-57: the zero-length strip and its up trace are one hit.
for m in (56.875, 57.375):
    e.cut(m, 12)
    e.air(m, 13)

# m6.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(6.75, 0, 7, 0)
e.line(6.75, 8, 7, 12)
e.line(8.75, 0, 9, 0)
e.kind(8.75, 12, 'CHR')
e.line(8.75, 12, 9, 12)
e.kind(10.75, 0, 'CHR')
e.line(10.75, 0, 11)
e.line(10.75, 12, 11)
e.line(32.75, 5, 33, 5)
e.line(32.75, 12, 33, 11)
e.line(33.75, 0, 34, 0)
e.line(33.75, 5, 34, 5)

# m67.6875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(67.6875, 12, 'CHR')
save(e, 635, 28)
