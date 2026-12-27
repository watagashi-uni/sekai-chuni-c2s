"""流星のパルス MASTER"""
from song import *
e = start()
# m53-54. Both hands hit every pair. The same side repeats
# at 156 ms, so lift only on the second hit of each group.
# m81-84. Keep the long slide on the right edge while the
# left taps, then let the two paths cross at 83.
# m92.5. The four ups alternate hands, 312 ms per hand.

# 17 and 19: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((17, 0), (19, 12)):
    e.line(m, x, m+0.25, x)
# 35 and 39: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((35.75, 12), (39.75, 0)):
    e.line(m, x, m+0.375, x)
# 58: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(58.25, 12, 58.5, 12)
# 66: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(66.25, 0, 66.5, 0)
# 85, 86 and 87: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((85, 0, 4), (85.375, 8, 8), (85.75, 0, 4), (86.125, 8, 8), (86.5, 0, 0), (87, 8, 8),
                (87.375, 0, 4), (87.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 88: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((88.125, 0, 4), (88.5, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 173, 31)
