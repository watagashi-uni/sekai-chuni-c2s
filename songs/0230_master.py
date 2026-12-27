"""サラマンダー MASTER"""
from song import *

e = start()
# m11, 15 and 51: same-hand repeats in 174 ms, keep the later
# lift. At m73-76 the other hand takes each new strip outside
# the releasing edge. Preserve the widening holds at m106-107.

# 7, 20 and 24: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7, 0, 3), (20.375, 12, 12), (24.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 13: open out from the paired slide releases to the next chord.
e.line(13.5, 3, 13.75, 0)
e.line(13.5, 8, 13.75, 11)
# 28 and 64: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((28.375, 0), (64.375, 12)):
    e.line(m, x, m+0.375, x)
save(e, 230, 30)
