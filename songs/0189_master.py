"""ノマド MASTER"""
from song import *
e = start()

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 16.9375, 0)
e.line(16.75, 13, 16.9375, 13)
e.line(17.75, 0, 17 + 23/24, 4)
e.line(17.75, 13, 17 + 23/24)

# 21 and 25: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((21, 0), (25, 12)):
    e.line(m, x, m+0.125, x)
# 21, 25 and 26: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((21.5, 12, 12), (25.5, 0, 0), (26.25, 1, 4)):
    e.line(m, x, m+0.125, y)
# 26: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(26.5, 4, 26+17/24)
e.line(26.5, 8, 26+17/24, 12)
save(e, 189, 26)
