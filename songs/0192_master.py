"""去り人達のワルツ MASTER"""
from song import *
e = start()
# 26.5, 29.5 and 35.5: two flicks side by side close each phrase. The
# inner hand takes the gold key a beat later; the outer one has half a
# bar free and comes down in the middle with the next downbeat. At 35.5
# there is no gold key, so both stay up and share the wide one.
# 32.5 has a pair on every beat after it: nothing to add.
def land(m, x, m2, cell, w):
    e.line(m, x, m2, cell)
    e.c.lines[-1].points[-1] = (e.t(m2), cell, w, 5.0, True)

land(26.5, 0, 27, 4, 4)
land(29.5, 12, 30, 8, 4)
land(35.5, 0, 36, 3, 5)
land(35.5, 5, 36, 8, 5)

# 47.25-48.25: both strips end in a lift. The right hand takes the
# flick and the key in the middle, half a bar apart, and stays up between
# them. The left one is not needed before the curve at 48.25.
e.line(47.25, 3, 48.25, 0)
e.line(47.5, 5, 48, 5)

# 13, 19, 61, 63, 67 and 69: bring each raised hand back on its next
# hit after the gap.
for m, x, y in ((13.5, 0, 0), (19.5, 12, 12), (61.5, 0, 0), (63, 4, 0), (67.5, 12, 12), (69, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 192, 28)
