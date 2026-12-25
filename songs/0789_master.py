"""天秤、指先で触れて MASTER"""
from song import *
e = start()
# m42: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m78: keep the left on the zigzag and the right on its exit.
e.follow(78, 4)

# m1: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(1, 1, 1.25, 0)
e.line(1, 9, 1.25)
e.line(33.5, 0, 33.75, 4)
e.line(33.5, 8, 33.75, 8)
e.line(37, 4, 37.25, 1)
e.line(37, 8, 37.25, 11)
e.line(46, 0, 46.25, 0)
e.line(46, 12, 46.25, 12)

# m44/77: stay on the oscillating guide while the free
# hand plays the other side. Strike the centre again at m78.
e.follow(44, 0)
e.follow(77, 5)
save(e, 789, 28)
