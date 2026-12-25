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
save(e, 309, 27)
