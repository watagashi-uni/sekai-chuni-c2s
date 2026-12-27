"""君の夜をくれ MASTER"""
from song import *
e = start()

# m8.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8.375, 0, 8.5)
e.line(8.375, 13, 8.5, 8)
e.line(10.375, 0, 10.5, 4)
e.line(10.375, 13, 10.5)
e.line(26.125, 0, 26.3125)
e.line(26.125, 12, 26.3125, 8)
# 28.125: after the crossing, bring both releases in to the first
# centre tap. The following up still belongs to its own beat.
e.land_pair(28.125, 0, 11, 28.3125, 4)

# m38.4062: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(38.4062, 4, 'CHR')

# 13 and 17: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((13+5/6, 8), (17+5/6, 4)):
    e.line(m, x, m+1/6, x)
# 17: hold both hold releases up to the next chord.
e.line(17+1/3, 0, 17.5, 0)
e.line(17+1/3, 13, 17.5, 12)
save(e, 237, 27)
