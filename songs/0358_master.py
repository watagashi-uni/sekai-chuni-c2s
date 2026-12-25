"""心做し MASTER"""
from song import *
e = start()

# m20: carry the lifts across the gap to the next keys.
e.line(20, 0, 20.125, 5)
e.line(20, 7, 20.125, 12)
e.line(22, 5, 22.125, 5)
e.line(22, 12, 22.125, 12)
e.line(24, 5, 24.125, 5)
e.line(30, 0, 30.125, 5)
e.kind(30, 7, 'CHR')
e.line(30, 7, 30.125, 12)
save(e, 358, 26)
