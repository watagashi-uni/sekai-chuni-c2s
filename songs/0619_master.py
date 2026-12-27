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

# 5: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(5, 12, 5.125, 12)
# 6 and 7: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((6.3125, 0), (7, 12), (7.3125, 0)):
    e.line(m, x, m+0.125, x)
# 18: carry the left flick straight up to the next tap.
e.line(18.25, 0, 18.375, 3)
# 37 and 38: alternate the flicks over the rests, starting on the left.
for m, x, y in ((37.875, 0, 3), (38.875, 8, 11)):
    e.line(m, x, m+0.125, y)

# 20: alternate the two gold taps against the opposite lifts. The
# third tap hands off to two shared heads at the centre, one for each
# release.
e.lead_in(20, 0, 6, 5)
e.lead_in(20.1875, 8, 6, 5)
save(e, 619, 27)
