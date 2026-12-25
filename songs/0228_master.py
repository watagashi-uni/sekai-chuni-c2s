"""Goodbye MASTER"""
from song import *
e = start()

# m15.75: carry the lifts across the gap to the next keys.
e.line(15.75, 0, 16, 5)
e.line(15.75, 11, 16, 12)
e.line(19.75, 0, 20, 5)
e.line(19.75, 11, 20, 12)
e.kind(40, 0, 'CHR')
e.line(40, 0, 40.25, 3)
e.kind(40, 9, 'CHR')
e.line(40, 9, 40.25, 9)
e.line(41, 5, 41.25, 3)
e.line(41, 12, 41.25, 9)
save(e, 228, 25)
