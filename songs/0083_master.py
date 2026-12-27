"""Gimme×Gimme MASTER"""
from song import *
e = start()
# 7: land the broad up on the left part of the next chord.
# 14: the diagonal tip lifts into the next full-width slide.
e.kind(7.25, 1, 'CHR')
e.line(7.25, 1, 7.5, 1)
e.line(14+17/24, 6, 15)
e.long(15, 6).ex = True

# 23 and 39: one side stays up until its outside tap as the other
# hand lifts. Keep the real second ups and full width accents.
e.line(23.5, 9, 23.75, 13)
e.line(39.5, 3, 39.75, 1)

# 31: right, left, left, right on the two pairs of lifts.
# The middle two are 190 ms apart and both wide keys can alternate.
e.air(31+11/24, 9)

# 0, 1, 24, 52 and 53: bring each raised hand back on its next hit
# after the gap.
for m, x, y in ((0.875, 13, 13), (1+17/24, 5, 4), (24.75, 0, 4), (52.875, 0, 0), (53+17/24, 8, 8)):
    e.line(m, x, m+0.125, y)
# 13 and 20: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((13.75, 0), (20.5, 12)):
    e.line(m, x, m+0.25, x)
# 15, 32 and 33: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((15.5, 12, 8), (32.125, 0, 4), (33.125, 8, 8)):
    e.line(m, x, m+0.125, y)
# 32, 33 and 49: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((32.375, 0, 0), (33.375, 8, 12), (49.375, 8, 12)):
    e.line(m, x, m+0.125, y)
# 32 and 33: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32.625, 0, 4), (33.625, 8, 8)):
    e.line(m, x, m+0.125, y)
save(e, 83, 29)
