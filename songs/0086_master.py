"""on the rocks MASTER"""
from song import *
e = start()

# m6.125: Keep the source lifts on the original hits and releases.
e.air(6.125, 0, 'AIR')

# m10.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(10.375, 0, 'CHR')
e.line(10.375, 0, 10.75)
e.kind(10.375, 11, 'CHR')
e.line(10.375, 11, 10.75, 12)
e.line(33.75, 3, 34, 0)
e.line(33.75, 8, 34, 12)
save(e, 86, 27)
