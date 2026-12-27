"""未完成讃歌 MASTER"""
from song import *
e = start()
# m34.875 and 79.875. Keep both shaking diagonals through
# the crossing. Their teeth are part of the motion.
# m95-104. The waves pass from hand to hand while the other
# hand takes the taps and short diagonals. Keep all the turns
# of the last right slide through the double up at 104.

# 28 and 32: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((28.5, 11), (32.5, 0)):
    e.line(m, x, m+0.25, x)
# 82 and 90: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((82.125, 0), (90.125, 12)):
    e.line(m, x, m+0.25, x)
# 82, 90, 107 and 111: alternate the flicks, starting on the left.
# Leave the offbeats to the opposite hand.
for m, x in ((82.75, 0), (90.75, 12), (107.5, 0), (111.5, 12)):
    e.line(m, x, m+0.25, x)
# 84 and 92: alternate the flicks over the rests, starting on the left.
for m, x in ((84.125, 0), (92.125, 12)):
    e.line(m, x, m+0.25, x)
# 93 and 94: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((93, 8, 12), (93.25, 0, 0), (93.875, 0, 0), (94.125, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 254, 31)
