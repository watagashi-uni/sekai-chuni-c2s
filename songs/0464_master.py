"""Intergalactic Bound MASTER"""
from song import *
e = start()

# m4: carry the lifts across the gap to the next keys.
e.kind(4, 0, 'CHR')
e.line(4, 0, 4.375, 0)
e.kind(4, 12, 'CHR')
e.line(4, 12, 4.375, 7)
e.line(6, 0, 6.375, 5)
e.kind(6, 12, 'CHR')
e.line(6, 12, 6.375, 12)
e.kind(8, 0, 'CHR')
e.line(8, 0, 8.375, 0)
e.line(8, 12, 8.375, 7)
e.line(10, 0, 10.375, 5)
e.kind(10, 12, 'CHR')
e.line(10, 12, 10.375, 12)
save(e, 464, 26)
