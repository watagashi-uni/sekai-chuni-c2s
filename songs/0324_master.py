"""箱庭のコラル MASTER"""
from song import *
e = start()

# m30.875: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(30.875, 0, 'CHR')
e.line(30.875, 0, 31.125, 0)
e.kind(30.875, 8, 'CHR')
e.line(30.875, 8, 31.125, 7)
e.line(31.875, 0, 32.125, 0)
e.line(31.875, 12, 32.125)
e.kind(32.875, 5, 'CHR')
e.line(32.875, 5, 33.125)
e.kind(32.875, 12, 'CHR')
e.line(32.875, 12, 33.125, 12)
e.kind(33.875, 0, 'CHR')
e.line(33.875, 0, 34.125, 0)
e.kind(33.875, 7, 'CHR')
e.line(33.875, 7, 34.125)
save(e, 324, 27)
