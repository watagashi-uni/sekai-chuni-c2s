"""だれかの心臓になれたなら MASTER"""
from song import *
e = start()
# 63 and 67: each zigzag is on the other hand. Keep all
# three ups at 207 ms spacing, including the move inward and back.
for m, outer, inner in ((63, 1, 6), (67, 13, 8)):
    e.air(m+.25, outer)
    e.air(m+.375, inner)
save(e, 152, 29)
