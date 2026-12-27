"""ビターチョコデコレーション MASTER"""
from song import *
e = start()
# m13.125 and 21.125. Keep both mirrored stair-step slides.
# The free hand has all the taps on its own side.
# m55.25. The two outside ups alternate right and left before
# the two curved slides flick right together at 55.75.
# m79. The short holds climb in staggered pairs. Each has its
# own attack and release, including the repeated outer keys.

# 12, 13, 20, 21, 76 and 80: sustain the flicks over the long notes on
# the other side. Land on the next hit for that hand.
for m, x in ((12.875, 12), (13.875, 12), (20.875, 0), (21.875, 0), (76.875, 12), (80.875, 0)):
    e.line(m, x, m+0.25, x)
# 25: keep both hands up from the lifts to the next pair of hits.
e.line(25.625, 0, 25.875, 0)
e.line(25.625, 12, 25.875, 12)
# 40 and 44: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((40.875, 0), (44.875, 12)):
    e.line(m, x, m+0.25, x)
# 84: sustain the central flick over the rest and land on the tap.
e.line(84.875, 5, 85.125, 7)
save(e, 129, 32)
