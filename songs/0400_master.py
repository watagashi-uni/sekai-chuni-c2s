"""我らステインバスターズ！ MASTER"""
from song import *
e = start()

# 0, 41 and 45: both slides open outwards and end on a flick. The
# half beat after is empty, both hands stay up until the next pair.
e.line(0.75, 2, 1, 2); e.line(0.75, 13, 1, 13)
e.line(41.25, 2, 41.5, 2); e.line(41.25, 13, 41.5, 14)
e.line(45.25, 2, 45.5, 1); e.line(45.25, 13, 45.5, 13)

# 15, 36 and 39: one hand has the drawn strip (a flag, stairs, a
# bucket) for half a bar. The other was flicked up off its gold key,
# its next one is the head half a bar on.
e.line(15, 1, 15.5, 1)
e.line(36, 6, 36.5, 9)
e.line(39, 14, 39.5, 14)

# 5 and 25-27: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((5, 11, 8), (25.25, 0, 5), (26.25, 0, 5), (27.25, 0, 5)):
    e.line(m, x, m+5/24, y)
# 12 and 40: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((12.75, 5, 4), (12.75, 11, 7), (40.5, 5, 0), (40.5, 13, 11)):
    e.line(m, x, m+0.25, y)
# 16 and 40: alternate the hold releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((16, 0, 5), (40, 13, 8)):
    e.line(m, x, m+0.125, y)
# 16 and 40: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((16.25, 0, 5), (40.25, 13, 8)):
    e.line(m, x, m+0.125, y)
# 25: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(25.75, 11, 26, 8)
save(e, 400, 28)
