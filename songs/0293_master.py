"""アイロニ MASTER"""
from song import *
e = start()
# 8: two short shaking strips in the middle are flicked up and the
# song stops for more than a bar. Both hands stay up until 9.
e.line(8.1875, 5, 9, 0)
e.line(8.1875, 8, 9, 7)
# 43 and 46: a full-width pair of strips ends in a flick of both hands
# and the next phrase starts after a rest, one hand after the other.
for m, l, x, r, y in ((43+7/12, 43.875, 5, 43.75, 11), (46+17/24, 46+5/6, 3, 46.875, 8)):
    e.line(m, 0, l, x)
    e.line(m, 8, r, y)

# 27: alternate the slide releases, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((27, 4, 4), (27.25, 8, 12), (27.5, 0, 0)):
    e.line(m, x, m+5/24, y)
# 27: carry the right slide release straight up to the next tap.
e.line(27.75, 12, 27.875, 12)
# 29: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((29, 0), (29.25, 12), (29.5, 0), (29.75, 12)):
    e.line(m, x, m+0.125, x)
# 33, 34 and 38: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((33+1/3, 0, 0), (34+7/12, 0, 0), (38+7/12, 12, 8)):
    e.line(m, x, m+1/6, y)
# 37, 38 and 39: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((37, 0), (38, 12), (39, 12)):
    e.line(m, x, m+0.125, x)
# 37 and 39: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((37+7/12, 0), (39+7/12, 12)):
    e.line(m, x, m+1/6, x)
save(e, 293, 28)
