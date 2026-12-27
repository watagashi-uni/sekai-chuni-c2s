"""金時計 MASTER"""
from song import *
e = start()
e.flow()

# m10/14: the trace head carries the short hold into the arc.
for m, x in ((10.5, 1), (14.5, 12)):
    a, b = e.long(m, x, end=True), e.long(m, x)
    a.kind = 'SLD'
    a.points += b.points[1:]
    a.air = b.air
    e.c.longs.remove(b)

# m22.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.25, 0, 22.5, 0)
e.line(22.25, 11, 22.5, 11)
e.line(43, 0, 43.25)
e.line(43, 9, 43.25, 11)

# 10.25 and 14.25: three traces rock a single cell between
# the arc and the trace-headed strip. Stay down through the
# four short steps. Keep the visible midpoint and the join.
for m, x, y in ((10.25, 0, 1), (14.25, 12, 11)):
    arm = e.carry(m, x, (m+1/32, y, 4), (m+2/32, x, 4),
                  (m+3/32, y, 4), (m+4/32, x, 4))
    arm.points = [(t, a, w, v and t not in (e.t(m+1/32), e.t(m+3/32))) for t, a, w, v in arm.points]

# 2, 6 and 58: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((2.75, 11, 12), (6.75, 0, 0), (58, 8, 12)):
    e.line(m, x, m+0.25, y)
# 10 and 14: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((10, 12, 9), (14, 1, 4)):
    e.line(m, x, m+0.5, y)
# 18: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(18.25, 0, 18.5, 0)

# 59-65: from the centre go left twice, then right twice. The trace
# at the edge starts a hold without a second press.
for m, x, y in ((59.625, 5, 0), (61.625, 5, 0), (63.625, 5, 11), (65.625, 5, 11)):
    e.lead_in(m, x, 6, y)
save(e, 678, 28)
