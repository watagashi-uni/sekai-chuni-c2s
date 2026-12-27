"""コスモスパイス MASTER"""
from song import *
e = start()
# m9.625. The two full-width swipes can alternate hands.
# Right takes the first, left takes the answer 182 ms later.
e.air(9.625, 12, 'AUR')

# m40.375. The three stars are separate pairs, lifting only
# on the last. At 64.9375 the moving boundaries themselves
# draw the stars. Keep both outlines without extra hits.
# m72.375. Preserve all 112 source points as the pulse
# accelerates and then slows again before the up.

# 25: open out from the paired slide releases to the next chord.
e.line(25.75, 0, 26, 0)
e.line(25.75, 8, 26, 12)
# 30 and 38: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x in ((30, 12), (30.5, 0), (38, 0), (38.5, 12)):
    e.line(m, x, m+0.25, x)
# 44-49: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((44, 0, 4), (44.5, 12, 8), (45, 0, 0), (46, 0, 0), (47, 12, 12), (48, 0, 0),
                (48.5, 12, 12), (49, 0, 0)):
    e.line(m, x, m+0.25, y)
# 67-71: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((67, 12), (68, 0), (70, 12), (71, 0)):
    e.line(m, x, m+0.25, x)
save(e, 233, 31)
