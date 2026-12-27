"""だれかの心臓になれたなら MASTER"""
from song import *
e = start()
# 63 and 67: each zigzag is on the other hand. Keep all
# three ups at 207 ms spacing, including the move inward and back.
for m, outer, inner in ((63, 1, 6), (67, 13, 8)):
    e.air(m+.25, outer)
    e.air(m+.375, inner)

# 63 and 67: sustain only the last of the three ups as the
# zigzag retreats to the edge. Return to the vacated middle.
e.line(63.5, 0, 63.75, 5)
e.line(67.5, 12, 67.75, 7)
save(e, 152, 29)
