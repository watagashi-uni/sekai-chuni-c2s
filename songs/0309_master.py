"""Afterglow MASTER"""
from song import *
e = start()

# m16.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(16.375, 5, 'CHR')
e.line(16.375, 5, 16.5, 0)
e.line(16.375, 13, 16.5, 11)
e.line(19.75, 5, 19.875, 5)
e.kind(19.75, 8, 'CHR')
e.line(19.75, 8, 19.875)
e.kind(44.125, 0, 'CHR')
e.line(44.125, 0, 44.375, 5)
e.line(44.125, 7, 44.375, 12)
e.line(51.5, 0, 51.75, 3)
e.line(51.5, 11, 51.75, 8)

# 30, 38, 49 and 55: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((30.5, 8, 12), (38.5, 0, 0), (49.5, 8, 13), (55.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 58: hold both flicks up to the next chord.
e.line(58.25, 0, 58.75, 0)
e.line(58.25, 11, 58.75, 13)

# 30.125: play the two full-width accents left then right. The left
# drops back to start the slide under the next right lift.
e.air(30.125, 0, 'AUL')
save(e, 309, 27)
