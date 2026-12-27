"""DREAM PLACE MASTER"""
from song import *
e = start()
# 1 and 5: the third up stays over its edge while the other
# hand bends inward. At 15 and 36 the last up spans the field.
for m, x in ((1.375, 11), (5.375, 0), (40.75, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, x)
# 15.75: lead into the right end of the descending stair.
# The repeat has a double, so leave that one centred.
e.line(15.75, 8, 16, 11)
e.line(36.75, 8, 37)

# 19, 20 and 56: one arm steps through all three ups (221 ms),
# the other taps a stationary lane between them. Hold the last up
# until that hand returns after the gap.
for m, x in ((19.5625, 4), (20.4375, 7), (20.5625, 9),
             (56.4375, 12), (56.5625, 9)):
    e.air(m, x)
for m, x, b, y in ((19.6875, 0, 20.0625, 8), (20.6875, 12, 21, 12),
                   (56.6875, 7, 57, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)

# 69 and 73: mirror the paired returns from slide and tap.
for m, x, y, a, b in ((69.6875, 7, 12, 0, 5), (73.6875, 5, 0, 12, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.1875, y)
    e.line(m, a, m+.1875, b)

# 8 and 12: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8, 0, 4), (12, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 10 and 14: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((10, 11), (14, 0)):
    e.line(m, x, m+0.1875, x)
save(e, 252, 29)
