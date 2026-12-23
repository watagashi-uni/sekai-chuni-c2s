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
save(e, 398, 28)
