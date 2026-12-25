"""飾って MASTER"""
from song import *
e = start()

# m16: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(16, 0, 'CHR')
e.line(16, 0, 16.125, 4)
e.kind(16, 12, 'CHR')
e.line(16, 12, 16.125)
e.kind(20, 0, 'CHR')
e.line(20, 0, 20.125)
e.kind(20, 12, 'CHR')
e.line(20, 12, 20.125, 9)
e.line(37, 0, 37.125, 4)
e.line(37, 12, 37.125)

# m4-7: stay on the left edge as the guide breathes outward.
e.kind(4, 7, 'CHR')
e.follow(4, 7)
save(e, 572, 27)
