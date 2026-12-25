"""からくりピエロ MASTER"""
from song import *
e = start()

# m8: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8, 0, 8 + 5/24, 5)
e.line(8, 12, 8 + 5/24)
e.line(9, 0, 9 + 5/24)
e.line(9, 7, 9 + 5/24, 7)
e.line(10, 5, 10 + 5/24, 5)
e.line(10, 12, 10 + 5/24)
e.line(12, 0, 12 + 5/24)
e.line(12, 8, 12 + 5/24, 12)
e.line(13, 5, 13 + 5/24, 0)
e.line(13, 12, 13 + 5/24)
e.line(14, 0, 14 + 5/24)
e.line(14, 7, 14 + 5/24, 12)
save(e, 147, 27)
