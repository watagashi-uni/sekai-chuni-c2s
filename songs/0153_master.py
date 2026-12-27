"""Miku MASTER"""
from song import *
e = start()
# 5-8: the outside up returns first. Follow the two curving
# releases to the next real taps while the other arm stays down.
for m, x in ((5, 12), (7, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, x)
for m, x, delta, y in ((5.5, 0, .25, 5), (6, 7, .1875, 12),
                       (7.5, 12, .25, 7), (8, 5, .1875, 0)):
    e.line(m, x, m+delta, y)

# 14, 35 and 39: the raised hand lands on the next slide.
for m, x in ((14.75, 5), (35, 0), (39, 12)):
    e.kind(m, x, 'CHR')
    e.long(m+.25, x).ex = True
    e.line(m, x, m+.25)
# 57: the intervening hit belongs to the left hand.
e.air(57.875, 9)

# 2-4 and 49-53: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((2, 12), (4, 0), (49, 12), (53, 0)):
    e.line(m, x, m+0.1875, x)
# 10 and 58: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((10.75, 3, 5), (58.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 21 and 23: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((21, 0, 4), (21, 12, None), (21.5, 0, None), (21.5, 12, 8), (23, 0, None), (23, 12, 8),
                (23.5, 0, 4), (23.5, 12, None)):
    e.line(m, x, m+0.125, y)
# 35 and 39: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((35.5, 0), (39.5, 12)):
    e.line(m, x, m+0.25, x)
# 66: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(66.875, 0, 67.125, 0)
save(e, 153, 29)
