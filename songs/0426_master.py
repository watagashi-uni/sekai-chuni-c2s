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

# 9 and 14: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9.75, 11, 8), (14, 0, 0)):
    e.line(m, x, m+0.25, y)
# 15: open out from the paired hold releases to the next chord.
e.line(15.125, 4, 15.25, 0)
e.line(15.125, 8, 15.25, 11)
# 15 and 35: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m, x in ((15.875, 4), (35.25, 0)):
    e.line(m, x, m+0.25, x)
# 25: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(25.75, 0, 26, 0)
# 37 and 39: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((37.25, 12), (39.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 426, 27)
