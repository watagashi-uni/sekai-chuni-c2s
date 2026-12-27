"""パレットには君がいっぱい MASTER"""
from song import *
e = start()
# 31, 35, 50 and 53: a double flick, then a stair of three that starts on
# one side and walks to the other. The near hand plays the first two, the
# far one stays up half a second and comes down on the third. In pairs
# with left and right exchanged. 30 and 34 begin alike but run on to the
# edge and strike it twice, which needs both hands: no line there.
for m, x, y in ((31.1875, 11, 8), (35.1875, 0, 4), (50.6875, 12, 8), (53.6875, 0, 4)):
    e.line(m, x, m+.25, y)

# 21-26: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((21.5, 12, 8), (21.75, 12, 8), (22, 12, 8), (22.25, 12, 8), (25.5, 0, 4),
                (25.75, 0, 4), (26, 0, 4), (26.25, 0, 4)):
    e.line(m, x, m+0.125, y)
# 31, 35 and 36: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((31.9375, 11, 8), (35.9375, 1, 4), (36.1875, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 32: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(32.1875, 12, 32.4375, 8)
# 46 and 47: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((46.9375, 12, 8), (47.1875, 0, 4), (47.4375, 12, 8), (47.6875, 0, 4)):
    e.line(m, x, m+0.125, y)
save(e, 214, 28)
