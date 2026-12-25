"""Copycat MASTER"""
from song import *
e = start()

# m8: carry the lifts across the gap to the next keys.
e.line(8, 5, 8.25, 0)
e.line(8, 8, 8.25, 13)
e.line(9, 5, 9.25, 0)
e.line(9, 8, 9.25, 13)
e.line(10, 5, 10.25, 5)
e.line(10, 8, 10.25, 13)
save(e, 247, 25)
