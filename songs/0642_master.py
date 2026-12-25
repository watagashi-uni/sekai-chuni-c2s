"""このまんまでいこう MASTER"""
from song import *
e = start()
# m61.25: follow the guide on the floor from the non-flick head.
e.ground()

# m64.75: lift from the closing strip for the central up trace.
for m in (64.75,):
    e.cut(m, 4)
    e.long(m, 4, end=True).air = 'AIR'

# m4.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.25, 0, 'CHR')
e.line(4.25, 0, 4.5)
e.kind(4.25, 8, 'CHR')
e.line(4.25, 8, 4.5, 12)
e.kind(8.25, 0, 'CHR')
e.line(8.25, 0, 8.5, 0)
e.kind(8.25, 5, 'CHR')
e.line(8.25, 5, 8.5)
e.line(15.75, 0, 16, 3)
e.line(15.75, 11, 16, 9)

# m2.1875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(2.1875, 5, 'CHR')
e.kind(6.1875, 3, 'CHR')
e.kind(16.5625, 8, 'CHR')
e.kind(28.6875, 9, 'CHR')
e.kind(66.1875, 5, 'CHR')
e.kind(67.3125, 12, 'CHR')
e.kind(67.625, 7, 'CHR')
save(e, 642, 28)
