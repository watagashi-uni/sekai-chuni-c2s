"""雪がとける前に MASTER"""
from song import *
e = start()
e.flow()

# m34.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(34.25, 0, 34.5, 3)
e.line(34.25, 11, 34.5)
e.kind(35, 0, 'CHR')
e.line(35, 0, 35.375, 0)
e.kind(35, 9, 'CHR')
e.line(35, 9, 35.375, 12)
e.line(37, 0, 37.375, 3)
e.line(37, 12, 37.375, 9)
e.line(48.75, 0, 49, 0)
e.line(48.75, 12, 49, 11)

# m8.8125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(8.8125, 9, 'CHR')
e.kind(34.8125, 9, 'CHR')
e.long(50.375, 8).ex = True
e.kind(60.5625, 8, 'CHR')
e.kind(60.8125, 9, 'CHR')
save(e, 613, 28)
