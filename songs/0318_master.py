"""Sharing The World MASTER"""
from song import *
e = start()

# m8.75: carry the lifts across the gap to the next keys.
e.line(8.75, 0, 9, 0)
e.line(8.75, 11, 9, 7)
e.line(29, 3, 29.25, 3)
e.line(29, 9, 29.25, 13)
e.line(46.625, 5, 46.875, 0)
e.line(46.625, 13, 46.875, 8)
e.line(48.625, 0, 48.875, 5)
e.line(48.625, 13, 48.875, 13)
save(e, 318, 27)
