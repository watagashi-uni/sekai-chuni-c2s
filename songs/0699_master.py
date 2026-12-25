"""Catch the Wave MASTER"""
from song import *
e = start()

# m33: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(33, 0, 33.1875, 0)
e.line(33, 9, 33.1875)
e.line(37, 0, 37.1875)
e.line(37, 9, 37.1875, 11)
e.line(41, 0, 41.1875)
e.line(41, 8, 41.1875, 7)
e.line(42, 0, 42.1875, 3)
e.line(42, 8, 42.1875)
save(e, 699, 27)
