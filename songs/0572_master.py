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

# 17-22: bring each raised hand back on its next tap after the gap.
for m, x, y in ((17, 12, 9), (18, 0, 4), (21, 0, 4), (22, 12, 9)):
    e.line(m, x, m+0.125, y)
# 32: keep the left hand up from the hold release to the next tap while
# the right follows the long note.
e.line(32.75, 0, 32.875, 3)
# 41: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(41, 0, 41.125, 3)
save(e, 572, 27)
