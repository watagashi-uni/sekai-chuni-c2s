"""ファイター MASTER"""
from song import *
e = start()
# m1.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m35: follow both inward guides to the centre trace.
for x, y in ((0, 5), (11, 8)):
    e.carry(35, x, (35 + 4/384, (x+y)//2, 4), (35 + 8/384, y, 3))
# m55: both arms share the wide strike. Show the outward
# flicks by widening from that strike into the two paths.
e.cut(55.875, 7)
for x in (0, 8):
    e.cut(55 + 340/384, x)
    arm = e.long(55.875, x)
    arm.points.insert(1, (e.t(55.875)+4, x, 8, False))
    arm.points[0] = (e.t(55.875), max(1, x), 7, True)
    arm.ex = True
save(e, 684, 28)
