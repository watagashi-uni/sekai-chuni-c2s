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

# 6 and 7: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((6.75, 11, 11), (7.75, 0, 1)):
    e.line(m, x, m+0.25, y)
# 8: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(8.25, 1, 8.5625, 4)
# 8 and 65: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((8.75, 11, 11), (65.5, 11, 7), (65.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 25 and 33: carry the right-hand slide releases to the next hits while
# the left hand takes the ground notes.
for m in (25.5, 33.5):
    e.line(m, 11, m+0.5, 11)
# 40 and 65: bring each raised hand back on its next tap after the gap.
for m, x, y in ((40, 4, 0), (40.25, 7, 11), (65, 11, 7), (65.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 533, 29)
