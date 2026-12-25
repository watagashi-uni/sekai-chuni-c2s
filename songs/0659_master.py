"""あなたの空が泣くのなら MASTER"""
from song import *
e = start()
# m11.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m35.75: carry the lifts across the gap to the next keys.
e.line(35.75, 0, 35.875, 0)
e.line(35.75, 9, 35.875, 5)
e.line(36.75, 0, 36.875, 1)
e.line(36.75, 5, 36.875, 7)

# m12-13: the trace before each four-tick exit is still
# on the stationary part of the strip. Light that step.
for m in (12.25, 12.75, 13.25, 13.75):
    e.cut(m, 7)
    arm = e.long(m - .25, 7)
    arm.points[-2] = (e.t(m), 7, 2, True)

# m37.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(37.25, 3).ex = True
save(e, 659, 25)
