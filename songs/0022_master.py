"""命に嫌われている MASTER"""
from song import *
e = start()

# m22/30, 39-40, 66 and 68: the next diagonal starts
# on the neighbouring keys. Keep each head and the outer taps.

# 34 and 36: alternate the flicks over the rests, starting on the
# right.
for m, x in ((34.75, 13), (36.75, 0)):
    e.line(m, x, m+0.25, x)
# 38 and 45: carry the right-hand flicks to the next slides while the
# left hand takes the offbeats.
for m, x, y in ((38.75, 13, 8), (45.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 40: carry the paired lifts over the gap to the two new heads.
e.line(40.75, 0, 41, 0)
e.line(40.75, 13, 41, 13)
# 42-54: bring each raised hand back on its next hit after the gap.
for m, x, y in ((42.75, 13, 11), (44.75, 0, 0), (46.75, 5, 0), (50.25, 12, 9), (52.25, 0, 0),
                (54.25, 12, 9)):
    e.line(m, x, m+0.25, y)
save(e, 22, 30)
