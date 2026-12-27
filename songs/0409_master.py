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

# 9: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(9, 0, 9.125, 0)
# 18: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((18.5, 12, 8), (18.75, 0, 5)):
    e.line(m, x, m+0.125, y)
# 27: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(27, 11, 27.25, 9)
save(e, 409, 25)
