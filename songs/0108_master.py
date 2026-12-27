"""愛されなくても君がいる MASTER"""
from song import *
e = start()

# m48: carry the lifts across the gap to the next keys.
e.line(48, 0, 48.25, 5)
e.line(48, 12, 48.25, 12)
e.line(56, 0, 56.25, 0)
e.line(56, 12, 56.25, 7)

# 21 and 23: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x in ((21, 0), (21.5, 0), (23, 12)):
    e.line(m, x, m+0.25, x)
# 41 and 42: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((41.875, 12), (42.875, 0)):
    e.line(m, x, m+0.375, x)
# 72 and 74: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((72, 8, 8), (72.375, 0, 4), (74, 0, 4), (74.375, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 108, 27)
