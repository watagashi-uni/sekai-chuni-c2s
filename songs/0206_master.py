"""君色マリンスノウ MASTER"""
from song import *
e = start()
# m63 and 71.375. Keep the alternating short holds and
# every pulse of the two later braided slides.
# m114.25-121. The wide strip narrows while the other hand
# takes the three accents, then joins it for the long waves.
# m121.281. The pairs are just 118 ms apart. Lift right first
# and left as right comes back down to start the final arc.

# 25, 26 and 27: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((25.25, 0, 4), (26.25, 12, 8), (27.25, 0, 4)):
    e.line(m, x, m+0.375, y)
# 58: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(58.875, 0, 59.25, 0)
# 88 and 94: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((88, 0, 0), (94.5, 0, 0), (94.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 109: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(109.5, 0, 110, 0)
e.line(109.5, 12, 110)
save(e, 206, 31)
