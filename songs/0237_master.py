"""君の夜をくれ MASTER"""
from song import *
e = start()

# m8.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8.375, 0, 8.5)
e.line(8.375, 13, 8.5, 8)
e.line(10.375, 0, 10.5, 4)
e.line(10.375, 13, 10.5)
e.line(26.125, 0, 26.3125)
e.line(26.125, 12, 26.3125, 8)
e.line(28.125, 0, 28.3125)
e.line(28.125, 11, 28.3125)

# m38.4062: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(38.4062, 4, 'CHR')
save(e, 237, 27)
