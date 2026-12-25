"""On&On MASTER"""
from song import *
e = start()
# m1.5: follow the guide on the floor from the non-flick head.
e.ground()

# m30-31: only the opposite trace swipes. The held hand
# already catches the gold trace at each outer release.
e.cut(30.5, 11)
e.cut(31.5, 0)

# m32.875: carry the lifts across the gap to the next keys.
e.line(32.875, 0, 33.375, 0)

# m58: the last short hold has no head. Keep the release
# but turn the joint into a step under the held finger.
arm = e.long(58 + 304/384, 7, end=True)
rest = e.long(58 + 304/384, 7)
arm.points.append(rest.points[-1])
e.c.longs.remove(rest)
save(e, 426, 27)
