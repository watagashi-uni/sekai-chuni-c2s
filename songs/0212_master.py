"""星空のメロディー MASTER"""
from song import *
e = start()

# m0.875: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(0.875, 0, 1.125)
e.line(0.875, 7, 1.125, 8)
e.line(34.125, 5, 34.375, 0)
e.line(34.125, 12, 34.375, 7)
save(e, 212, 27)
