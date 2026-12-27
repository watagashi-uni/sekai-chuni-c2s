"""相生 MASTER"""
from song import *
e = start()

# m22.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.625, 0, 23, 4)
e.kind(22.625, 7, 'CHR')
e.line(22.625, 7, 23, 8)
e.line(31.75, 0, 32, 0)
e.line(31.75, 11, 32, 7)
e.line(49, 7, 49.25)
e.line(49, 12, 49.25)

# 1, 2 and 3: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((1, 0, 4), (1.375, 0, 4), (1.75, 0, 0), (2, 12, 8), (2.375, 0, 0), (3, 12, 8),
                (3.375, 12, 8), (3.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 4: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((4, 0, 4), (4.375, 12, 11)):
    e.line(m, x, m+0.25, y)
# 51 and 75: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((51, 12), (75, 0)):
    e.line(m, x, m+0.375, x)
# 82 and 85: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((82, 12), (85, 0)):
    e.line(m, x, m+0.25, x)
save(e, 351, 26)
