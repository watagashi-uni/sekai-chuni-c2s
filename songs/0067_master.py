"""自傷無色 MASTER"""
from song import *
e = start()

# m5.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(5.75, 5, 6, 0)
e.kind(5.75, 12, 'CHR')
e.line(5.75, 12, 6)
e.kind(9.75, 0, 'CHR')
e.line(9.75, 0, 10, 5)
e.line(9.75, 7, 10, 12)
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 1)
e.kind(17.5, 8, 'CHR')
e.line(17.5, 8, 17.75, 12)

# 11: carry the right slide release inwards to the next tap.
e.line(11.75, 12, 11+11/12, 8)
# 31 and 39: alternate the flicks over the rests, starting on the left.
for m, x, y in ((31.25, 0, 0), (31.5, 11, 11), (39, 4, 4), (39.25, 8, 11)):
    e.line(m, x, m+1/6, y)
# 43: carry the left flick straight up to the next tap.
e.line(43.75, 0, 44, 0)
save(e, 67, 26)
