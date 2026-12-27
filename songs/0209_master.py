"""メタモリボン MASTER"""
from song import *
e = start()

# m5.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(5.5, 0, 5.75, 3)
e.line(5.5, 13, 5.75, 11)
e.line(11.75, 0, 12, 0)
e.kind(11.75, 12, 'CHR')
e.line(11.75, 12, 12, 13)
e.line(13.5, 0, 13.75, 3)
e.line(13.5, 8, 13.75, 11)
# 19: the crossed strips open out. Bring both hands straight down on
# the full-width hit before the taps narrow.
e.land_pair(19, 0, 12, 19.25, 8)

# 0, 2 and 15: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((0.75, 11, 8), (2.75, 3, 5), (15.75, 0, 5)):
    e.line(m, x, m+0.25, y)
# 1-3 and 45-47: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((1.25, 11, 8), (3.25, 3, 5), (45.25, 11, 9), (47.25, 3, 4)):
    e.line(m, x, m+0.25, y)
# 1, 17 and 46: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((1.75, 8, 11), (17.5, 0, 1), (46.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 25: hold both slide releases up to the next chord.
e.line(25.5, 0, 25.75, 0)
e.line(25.5, 12, 25.75, 12)
# 32-37: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((32.5, 12, 8), (33.5, 0, 4), (36.5, 0, 4), (37.5, 12, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 209, 26)
