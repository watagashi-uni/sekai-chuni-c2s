"""ECHO MASTER"""
from song import *
e = start()

# m20.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21, 4)
e.line(20.75, 5, 21)
e.kind(21.75, 5, 'CHR')
e.line(21.75, 5, 22)
e.line(21.75, 12, 22, 12)
e.line(24.75, 7, 25)
e.kind(24.75, 12, 'CHR')
e.line(24.75, 12, 25, 8)
e.line(25.75, 0, 26, 0)
e.kind(25.75, 7, 'CHR')
e.line(25.75, 7, 26)

# 7: carry both releases to the left in parallel across the rest.
e.line(7.375, 4, 7.75, 0)
e.line(7.375, 12, 7.75, 7)
save(e, 100, 26)
