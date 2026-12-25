"""Connecting MASTER"""
from song import *
e = start()
# m20.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m20: keep the alternating strikes opposite each lift.
# m41-43: each pair of guides shares a centre trace. Both
# hands stay down through the five openings and returns.
e.c.lines = [l for l in e.c.lines if not e.t(41.25) < l.points[0][0] < e.t(43.75)]
e.c.longs = [l for l in e.c.longs if not e.t(41.25) < l.tick < e.t(43.75)]
e.clear(41.25, 43.78)
for x, y in ((0, 3), (11, 8)):
    points = []
    for i in range(6):
        m = 41.25 + i/2
        points.extend([(m, x, 5), (m + 3/384, y, 5, False), (m + 6/384, 5, 6)])
    e.slide(*points, ex=True)
save(e, 619, 27)
