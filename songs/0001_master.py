"""Tell Your World MASTER"""
from song import *
e = start()

# m7: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(7, 0, 'CHR')
e.line(7, 0, 7.375)
e.kind(7, 12, 'CHR')
e.line(7, 12, 7.375, 8)
e.kind(15, 0, 'CHR')
e.line(15, 0, 15.375, 4)
e.kind(15, 12, 'CHR')
e.line(15, 12, 15.375)
e.line(26.125, 5, 26.375, 4)
e.line(26.125, 12, 26.375, 12)
e.line(28.125, 0, 28.375)
e.line(28.125, 7, 28.375, 7)
e.line(34.125, 0, 34.375, 0)
e.line(34.125, 8, 34.375, 8)
e.line(36.125, 4, 36.375)
e.line(36.125, 12, 36.375, 12)
e.line(38.125, 0, 38.375)
e.line(38.125, 11, 38.375, 12)

# 68: keep both hands up from the lifts to the next pair of hits.
e.line(68.75, 1, 69, 0)
e.line(68.75, 12, 69, 11)
save(e, 1, 26)
