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
save(e, 153, 29)
