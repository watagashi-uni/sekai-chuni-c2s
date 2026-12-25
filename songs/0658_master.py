"""上弦の月 MASTER"""
from song import *
e = start()
e.flow()

# m2-3: each zigzag stays under one hand while the other taps.
e.follow(2, 3)
e.follow(3, 11)

# m12.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(12.75, 0, 12.875, 0)
e.line(13.75, 3, 13.875)
e.line(14.75, 7, 14.875, 13)

# m37.9375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(37.9375, 5, 'CHR')
save(e, 658, 28)
