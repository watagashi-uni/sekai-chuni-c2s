"""幽霊東京 MASTER"""
from song import *
e = start()
# 16: both strips end in a lift and the full-width head comes a beat
# later. Both hands stay up and come down on it together.
for x in (0, 12):
    e.line(16, x, 16.25, x)
# 29 and 30: three double flicks walk to the right, then a beat of rest.
# The last pair stays up for it, each hand down on its own next key.
e.line(29.375, 12, 29.625, 12)
e.line(29.375, 5, 29.6875, 5)
e.line(30.375, 12, 30.625, 12)
e.line(30.375, 5, 30.625, 0)

# 18 and 20: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((18, 4), (20, 8)):
    e.line(m, x, m+0.125, x)
# 18 and 20: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((18.125, 8), (18.25, 0), (18.375, 12), (20.125, 4), (20.25, 12), (20.375, 0)):
    e.line(m, x, m+0.125, x)
# 29 and 30: carry both flicks to the right in parallel across the
# rest.
for m in (29.1875, 30.1875):
    e.line(m, 3, m+0.1875, 5)
    e.line(m, 9, m+0.1875, 12)
# 40 and 41: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((40, 0), (41, 12)):
    e.line(m, x, m+0.125, x)
# 55 and 56: bring each raised hand back on its next tap after the gap.
for m, x, y in ((55, 0, 4), (55.1875, 12, 8), (56, 12, 8), (56.1875, 0, 4)):
    e.line(m, x, m+0.125, y)
save(e, 102, 28)
