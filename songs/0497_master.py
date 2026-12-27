"""烈火 MASTER"""
from song import *
e = start()

# m49.875: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(49.875, 0, 50.125, 0)
e.line(49.875, 11, 50.125)

# 29 and 31: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.875, 8, 12), (31.875, 5, 0)):
    e.line(m, x, m+0.25, y)
# 57 and 59: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((57.875, 0, 0), (59.875, 13, 12)):
    e.line(m, x, m+0.25, y)
save(e, 497, 27)
