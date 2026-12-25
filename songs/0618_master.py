"""Fondant Step MASTER"""
from song import *
e = start()
# m1: follow the guide on the floor from the non-flick head.
e.ground()

# m41.75: carry the lifts across the gap to the next keys.
e.line(41.75, 0, 42, 0)
e.line(41.75, 5, 42, 5)
e.kind(49.75, 1, 'CHR')
e.line(49.75, 1, 50, 0)
e.line(49.75, 8, 50, 12)

# m15/19: stay at the edge after the crossing. The six
# traces share a lane while the opposite hand keeps tapping.
for m, x in ((15, 0), (19, 13)):
    e.follow(m, x)
save(e, 618, 26)
