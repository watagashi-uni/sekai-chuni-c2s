"""転生林檎 MASTER"""
from song import *
e = start()
# 2 and 27: stay up through the short rests and return on
# the staggered pickup. The later taps at 17 are all gold.
e.kind(2.5, 0, 'CHR')
e.line(2.5, 0, 2.75, 0)
e.kind(27.5, 0, 'CHR')
e.line(27.5, 0, 27+19/24, 5)
e.line(27.5, 8, 27.75, 9)
for m, x in ((17, 3), (17.25, 11), (17.5, 3), (17.625, 11), (17.75, 3)):
    e.kind(m, x, 'CHR')

# 4: the two slow guide strokes lie alongside the next tap.
# Use one straight edge per hand and keep each real strike.
for m, x, mid, y in ((4.75, 5, 3, 0), (4.875, 7, 9, 12)):
    e.cut(m, x)
    e.clear(m+1/16, m+.13, ('FLK',))
    e.slide((m, x, 4), (m+.05, mid, 4), (m+.125, y, 4))

# 29: with wide contacts the three-panel outward stroke
# misses the last trace even if the swipe continues to the edge.
e.clear(29.6875, 29.76, ('FLK',))
e.slide((29.6875, 9, 3), (29.6875+1/24, 11, 3), (29.75, 12, 3), ex=True)

# 52 and 56: both hands lift off. Re-enter the staggered
# curves one at a time, then the final chord together.
for m, x, b, y in ((52, 7, 52.25, 3), (52, 12, 52.375, 5),
                   (56, 0, 56.25, 3), (56, 4, 56.25, 9)):
    e.long(b, y).ex = True
    e.line(m, x, b, y)

# 64: the right hand can lift twice beside the left tap.
e.air(64.6875, 11, 'AUR')
save(e, 533, 29)
