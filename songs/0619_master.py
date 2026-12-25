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

# m8.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(8.375, 0, 'CHR')
e.line(8.375, 0, 8.625)
e.kind(8.375, 11, 'CHR')
e.line(8.375, 11, 8.625)
e.line(20.5, 0, 20.75)
e.line(20.5, 8, 20.75, 13)

# m5-8: the short repeated traces on each side belong to
# one guide. Keep the other hand's taps and true short strips.
for bar, x in ((5, 0), (6, 11), (7, 5)):
    for dt in (.125, .375, .625):
        e.drop(bar + dt, x)
e.follow(5, 5)
# m20: the second fork starts on the same trace as the first.
e.long(20 + 147/384, 5, slack=0).points[0] = (e.t(20 + 150/384), 5, 6, True)
save(e, 619, 27)
