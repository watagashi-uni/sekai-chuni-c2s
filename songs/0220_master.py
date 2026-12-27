"""ドーナツホール 2024 MASTER"""
from song import *
e = start()
# 0-8: the opening double up stays above the two outer keys.
# Repeat only on the incoming side of each later pickup. The
# last right-hand up in 8 leads into a real slide head.
for m, x, b in ((.625, 1, 1), (.625, 13, 1), (2.625, 1, 3),
                (4.5, 13, 5), (6.625, 1, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, x)
e.kind(8.5, 12, 'CHR')
e.long(8.875, 12).ex = True
e.line(8.5, 12, 8.875)

# 1-7: alternate the flicks over the rests, starting on the right.
for m, x, y in ((1, 12, 8), (3, 0, 4), (5, 12, 11), (7, 0, 1)):
    e.line(m, x, m+0.25, y)
# 1 and 3: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1.5, 12, 8), (3.5, 0, 4)):
    e.line(m, x, m+0.375, y)
# 2-8: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((2, 12, 11), (4, 0, 0), (6, 12, 11), (8, 0, 0)):
    e.line(m, x, m+0.25, y)
# 66 and 120: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((66.25, 0, None), (66.25, 8, 13), (120.25, 5, 0), (120.25, 11, None)):
    e.line(m, x, m+0.25, y)
# 80, 84 and 88: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((80.625, 12, 12), (84.625, 8, 12), (88.625, 12, 12)):
    e.line(m, x, m+0.25, y)
# 125, 126 and 127: alternate the flicks over the rests, starting on
# the left.
for m, x, y in ((125.75, 4, 0), (126.75, 8, 12), (127.75, 4, 0)):
    e.line(m, x, m+0.25, y)
save(e, 220, 29)
