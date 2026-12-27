"""ノンブレス・オブリージュ MASTER"""
from song import *
e = start()
# m0-4.5. The second hand joins at m2. Keep the staggered
# heads and all the small oscillations before the joint end.
# m38.5625 and 46.5625. The two arcs start separately but
# lift together. At m69 the right edge keeps shaking while
# the left hand releases at 70.75 and starts again at 71.

# 52: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(52, 0, 52.375, 5)
e.line(52, 8, 52.375)
# 60-64: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((60.375, 8, 8), (62.375, 0, 0), (62.75, 11, 12), (63.5, 11, 11), (64.625, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 60: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(60.75, 0, 61)
e.line(60.75, 8, 61, 12)
save(e, 268, 31)
