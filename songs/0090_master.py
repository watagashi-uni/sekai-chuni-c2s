"""限りなく灰色へ MASTER"""
from song import *
e = start()
# m28.75. Each strip pulses every three ticks. Both hands
# stay put until the paired ups. The m36.708 zigzags actually
# change sides, so keep the entire crossing as drawn.
# m42. The little centre holds release on alternating outer
# lifts. Keep each one short for the changes of hand.

# 22, 24 and 44: hold both flicks up to the next chord.
for m, x, y in ((22.5, 0, 0), (22.5, 11, 8), (24.375, 4, 0), (24.375, 8, 5), (44.75, 5, 0),
                (44.75, 13, 8)):
    e.line(m, x, m+0.25, y)
# 30 and 34: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((30+17/24, 0, 4), (34+17/24, 12, 8)):
    e.line(m, x, m+1/6, y)
# 37 and 39: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x in ((37.375, 0), (37.875, 12), (39.375, 12), (39.875, 0)):
    e.line(m, x, m+0.125, x)
# 45-48: bring each raised hand back on its next tap after the gap.
for m, x, y in ((45.25, 12, 12), (45.625, 8, 12), (46.25, 0, 0), (46.625, 4, 0), (47.25, 8, 12),
                (47.625, 8, 12), (48.25, 4, 0), (48.625, 4, 0)):
    e.line(m, x, m+0.125, y)
save(e, 90, 31)
