"""スターダストメドレー MASTER"""
from song import *

e = start()
# m17-22.25: play both interlocking parts, including the
# widening central strip and the closing exchange.
# m29-30: keep the pulsing right edge and four distinct
# short strikes on the left, each with its own swell.
# m48.25 and 51.25: start the next diagonal at the right
# edge of the centre line, keeping the original two attacks.
# m76-77 and 83-84: outside lifts are 353 ms apart, leaving
# the other hand free to play the inside taps and short curves.

# 44 and 88: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((44.5, 12), (88.5, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 88: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((44.875, 12, 8), (88.875, 0, 5)):
    e.line(m, x, m+0.375, y)
# 63: carry the right flick outwards to the next tap.
e.line(63.75, 8, 64, 13)
# 74 and 82: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((74.5, 0, 0), (74.5, 8, None), (82.5, 0, None), (82.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 75-76 and 83-84: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((75.625, 11, 12), (76.625, 0, 0), (83.625, 0, 0), (84.625, 11, 12)):
    e.line(m, x, m+0.25, y)
# 78 and 86: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((78.125, 0, 0), (86.125, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 380, 30)
