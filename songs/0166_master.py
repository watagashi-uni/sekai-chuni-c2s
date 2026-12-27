"""Glory Steady Go! MASTER"""
from song import *

e = start()
# m42: the full-width interleaves let the right hand take
# the centre up after the left. It can lift again 458 ms later
# as the other hand starts the inward slide.
e.air(42.25, 8, 'AIR')
# m31.5 and 34: keep the second of each same-hand pair, with
# the original chords and the shakes at m32 and 36 intact.

# 12 and 16: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12.1875, 11, 8), (16.1875, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 12 and 16: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((12.4375, 0, 4), (16.4375, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 14 and 41: hold both flicks up to the next chord.
for m, x, y in ((14.375, 5, 0), (14.375, 13, 13), (41.5, 0, 4), (41.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 24: hold both flicks up to the next chord.
e.line(24.9375, 0, 25.125, 4)
e.line(24.9375, 11, 25.125, 12)
save(e, 166, 30)
