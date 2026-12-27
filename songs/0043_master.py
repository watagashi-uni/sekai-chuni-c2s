"""ネクストネスト MASTER"""
from song import *

e = start()
# m14, 18, 22, 26: one hand follows the curve while the other
# hits two ups 234 ms apart. Keep the second lift only.
# Preserve the expanding tremolo at m30-31 and its mirror at m38-39.

# 0, 1 and 2: sustain the flicks over the long notes on the other side.
# Land on the next slide for that hand.
for m, x in ((0.125, 0), (0.625, 0), (1.125, 0), (2.125, 12), (2.625, 12)):
    e.line(m, x, m+0.125, x)
# 0, 1 and 2: sustain the flicks over the ground notes on the other
# side. Land on the next hit for that hand.
for m, x in ((0.375, 12), (0.875, 12), (1.375, 12), (2.375, 0), (2.875, 0)):
    e.line(m, x, m+0.125, x)
# 29 and 33: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((29.75, 9, 8), (33.75, 1, 4)):
    e.line(m, x, m+0.1875, y)
# 41: keep both hands up from the slide releases to the next pair of
# hits.
e.line(41.75, 1, 42, 5)
e.line(41.75, 11, 42, 12)
# 60, 61 and 62: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((60.125, 0, 0), (60.625, 9, 12), (61.125, 3, 0), (62.125, 12, 12), (62.625, 0, 0)):
    e.line(m, x, m+0.125, y)
save(e, 43, 30)
