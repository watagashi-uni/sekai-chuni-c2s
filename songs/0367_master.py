"""すきなことだけでいいです MASTER"""
from song import *
e = start()
# m0-4. The flashing fan is one continuous slide with jumps
# back to the narrow centre. Keep all of its resets.

# m11.75. The fifth gold hit stays down through four traces
# on the same keys. Give the short hold its original gold
# head, keeping the four preceding taps separate.
e.long(11.75, 7).ex = True

# m64.5. Both hands repeat after 214 ms. Lift only on the
# second pair and preserve the offset between the two halves.

# 8 and 10: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((8.125, 4), (10.125, 8)):
    e.line(m, x, m+0.25, x)
# 29-31 and 37-39: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((29.75, 11, 12), (31.75, 0, 0), (37.75, 11, 12), (39.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 32 and 40: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (32.625, 40.625):
    e.line(m, 11, m+0.25, 8)
# 46: carry the right flick inwards to the next tap.
e.line(46.75, 8, 47, 5)
# 61: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(61.625, 0, 62, 0)
e.line(61.625, 11, 62)
# 66 and 68: alternate the flicks over the rests, starting on the
# right.
for m, x in ((66.75, 11), (68.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 367, 31)
