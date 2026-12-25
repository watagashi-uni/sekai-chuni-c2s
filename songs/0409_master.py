"""25時の情熱 MASTER"""
from song import *
e = start()
# m21.25: follow the guide on the floor from the non-flick head.
e.ground()

# m28: carry the lifts across the gap to the next keys.
e.line(28, 0, 28.125, 0)
e.line(28, 11, 28.125, 13)
e.line(33, 0, 33.125, 4)
e.line(33, 8, 33.125, 9)
save(e, 409, 25)
