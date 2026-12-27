"""Beyond the way MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 17.5, 18.5, 18.75: a tap, a guide out to a trace and back to another,
# 0.24 s in all. The hand never leaves.
e.carry(17.5, 8, (17.5625, 12), (17.625, 7))
e.carry(18.5, 6, (18.5625, 0), (18.625, 5))
e.carry(18.75, 1, (18.8125, 5), (18.875, 0))

# 25-30: a saw. Each curve jumps back over a trace to where the next one
# starts, and that head is no strike in PJSK: one hand, one strip, as in bar 4.
for m, x, y, z in ((25, 0, 3, 5), (26, 12, 9, 7), (27, 5, 3, 0), (28, 7, 9, 12), (29, 0, 3, 5), (30, 12, 9, 7)):
    e.carry(m+7/32, z+1, (m+15/64, y), (m+1/4, x))
    e.carry(m+15/32, z+1, (m+31/64, y), (m+1/2, x))

# 47.2: both arms run into the holds in the middle over two traces.
e.carry(47+15/64, 1, (47.25, 1), (47+17/64, 3), (47+9/32, 4))
e.carry(47+15/64, 13, (47.25, 11), (47+17/64, 9), (47+9/32, 8))
# 51.7: the same to the right.
for x, y, z, w in ((1, 3, 5, 6), (8, 9, 12, 4)):
    e.cut(51.6875, y+1)
    e.carry(51+43/64, x, (51.6875, y), (51+45/64, z, w))
# 52.25: one hand holds the middle, the other passes over it from edge
# to edge three times and waits there. No strike after the first.
arm = e.long(52.25, 7); arm.points = [arm.points[0], arm.points[-1]]
e.carry(52+15/32, 13, (52+33/64, 0))
e.carry(52+43/64, 1, (52+23/32, 12))

# Lifts the draft thinned out: 0.24 s apart, both hands free.
e.air(17.75, 13); e.air(48.875, 1); e.air(48.875, 13); e.long(52.875, 13, end=True).air = 'AIR'

# 6.25 and 8.75: both hands off the full field, nothing until the
# outer pair. 24.6: left then right, both back on 25.
e.line(6.25, 2, 6.6875, 2); e.line(6.25, 13, 6.6875, 13)
e.line(8.75, 2, 9, 2); e.line(8.75, 13, 9, 13)
e.line(24.625, 1, 25, 1); e.line(24.75, 13, 25, 11)

# 5: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(5.6875, 8, 5.875, 12)
# 8 and 38: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((8.5, 0, 0), (8.5, 8, 8), (38.625, 3, 5), (38.625, 11, 12)):
    e.line(m, x, m+0.25, y)
# 12 and 36: alternate the flicks over the rests, starting on the left.
for m, x, y in ((12.75, 0, 0), (36.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 14, 20 and 56: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((14.625, 0, 0), (14.625, 8, 12), (20.625, 0, 0), (20.625, 12, 7), (56.875, 0, 0),
                (56.875, 12, 12)):
    e.line(m, x, m+0.125, y)
# 21: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(21.6875, 0, 21.875, 0)
# 43: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((43, 0, 4), (43.25, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 49 and 53: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((49.5, 11, 12), (53.5, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 398, 28)
