"""セカイ MASTER"""
from song import *
e = start()

# m32.1875: carry the lifts across the gap to the next keys.
e.line(32.1875, 12, 32.375, 12)
e.line(32.6875, 0, 32.875, 0)
e.line(40.1875, 0, 40.375, 4)
e.line(40.6875, 12, 40.875, 12)
save(e, 76, 27)
