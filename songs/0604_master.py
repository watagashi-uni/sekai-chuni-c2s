"""Packaged MASTER"""
from song import *
e = start()

# m17: carry the lifts across the gap to the next keys.
e.line(17, 0, 17.25, 5)
e.line(17, 9, 17.25, 12)
e.line(24.25, 0, 24.5, 0)
e.line(24.25, 8, 24.5, 12)
e.line(33, 0, 33.25, 0)
e.line(33, 9, 33.25, 8)
e.line(49, 0, 49.25, 3)
e.line(49, 8, 49.25, 9)
save(e, 604, 26)
