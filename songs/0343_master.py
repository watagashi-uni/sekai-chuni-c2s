"""スノーマン MASTER"""
from song import *
e = start()
# 5 and 8: the left up comes inward, then the two outer
# accents return to the middle in the order of the taps.
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 6, 5)
e.line(8, 0, 8.1875, 4)
e.line(8, 12, 8.25, 8)
# 10: lift to the returning left arc; 25: follow the raised
# inner tip back out while the other curve ends on the right.
e.long(10.1875, 4).ex = True
e.line(10, 0, 10.1875, 4)
e.line(25.75, 7, 26, 0)
# 35: keep the left accent over the stationary tap. At 70
# only the last of the widening ups rings over the rest.
e.kind(35, 0, 'CHR')
e.line(35, 0, 35.25, 0)
# 70: land the full-width up on the inner key, keeping the left tap
# and the following right slide independent.
e.line(70, 0, 70.1875, 7)
e.line(72, 0, 72.1875, 5)

# 4: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(4, 11, 4.1875, 12)
# 27, 31 and 62: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((27, 0, 0), (31, 11, 12), (62.5, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 28 and 32: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((28.75, 12), (32.75, 0)):
    e.line(m, x, m+0.25, x)
# 41: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(41.75, 11, 41.9375, 8)
# 54: open out from the paired flicks to the next chord.
e.line(54.75, 3, 55, 0)
e.line(54.75, 11, 55, 12)
# 61 and 65: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((61, 12), (65, 0)):
    e.line(m, x, m+0.1875, x)
save(e, 343, 29)
