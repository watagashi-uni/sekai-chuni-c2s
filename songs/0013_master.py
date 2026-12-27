"""Nostalogic MASTER"""
from song import *
e = start()
# 23: left, left, right, right. Each hand has 214 ms per
# chord, with no sustained touch preventing the original lifts.
e.air(23.5, 1, 'AUL')
e.air(23.75, 8, 'AUR')

# 12 and 14: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12, 8, 12), (14, 4, 0)):
    e.line(m, x, m+0.25, y)
# 31 and 35: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((31.75, 8, 12), (35.75, 5, 0)):
    e.line(m, x, m+0.25, y)
save(e, 13, 29)
