"""虚ろを扇ぐ MASTER"""
from song import *
e = start()

# m43.625: Keep the source lifts on the original hits and releases.
e.air(43.625, 4, 'AIR')

# m24.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(24.25, 0, 24.5, 0)
e.line(24.25, 8, 24.5, 12)
e.line(31.75, 0, 32, 5)
e.line(31.75, 12, 32, 12)
e.line(45.75, 0, 46, 0)
e.line(45.75, 5, 46, 7)
e.line(47.75, 7, 48)
e.line(47.75, 12, 48, 7)
save(e, 280, 27)
