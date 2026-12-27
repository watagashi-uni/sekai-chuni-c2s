"""星空のメロディー MASTER"""
from song import *
e = start()

# m0.875: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(0.875, 0, 1.125)
e.line(0.875, 7, 1.125, 8)
e.line(34.125, 5, 34.375, 0)
e.line(34.125, 12, 34.375, 7)

# 23: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(23.75, 12, 23.875, 8)
# 27: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(27.875, 11, 28, 13)
# 31, 39 and 44: alternate the slide releases over the rests, starting
# on the left.
for m, x, y in ((31.125, 0, 0), (39.125, 12, 12), (44.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 35: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(35.875, 0, 36, 0)
save(e, 212, 27)
