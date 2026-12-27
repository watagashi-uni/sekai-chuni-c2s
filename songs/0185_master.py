"""しっくおぶはうす！ MASTER"""
from song import *

e = start()
# m46-48: retain the ring and the crossing pair. The two short
# shaking figures at m48.125 and m48.5 frame a separate centre
# pulse. Keep its expansion and the double lift that follows.
# m57: the flickering strips trade sides without moving the taps.

# 48: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(48.75, 5, 49)
e.line(48.75, 8, 49, 12)
# 53 and 54: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((53, 12), (54, 0)):
    e.line(m, x, m+0.375, x)
# 59 and 63: alternate the slide releases, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x in ((59.5, 12), (63.5, 0)):
    e.line(m, x, m+0.375, x)
save(e, 185, 30)
