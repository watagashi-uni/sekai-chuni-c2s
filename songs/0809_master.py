"""敗走 MASTER"""
from song import *
e = start()
e.flow()

# m13: both trace heads continue the holds. Each hand
# follows its own curve until its original release.
for x in (0, 11):
    h, arm = e.long(13.5, x), e.long(13.75, x)
    h.kind = 'SLD'
    h.points += arm.points[1:]
    h.air = arm.air
    e.c.longs.remove(arm)
save(e, 809, 27)
