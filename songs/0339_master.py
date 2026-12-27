"""glow MASTER"""
from song import *
e = start()

# m13.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.75, 3, 'CHR')
e.line(13.75, 3, 13.875, 5)
e.kind(13.75, 11, 'CHR')
e.line(13.75, 11, 13.875)
e.kind(15.75, 0, 'CHR')
e.line(15.75, 0, 15.875)
e.kind(15.75, 7, 'CHR')
e.line(15.75, 7, 15.875)
e.kind(17.75, 3, 'CHR')
e.line(17.75, 3, 17.875)
e.kind(17.75, 11, 'CHR')
e.line(17.75, 11, 17.875, 8)

# m3.71875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(3.71875, 11, 'CHR')

# 4, 8, 31 and 41: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((4, 12), (8, 0), (31, 12), (41, 0)):
    e.line(m, x, m+0.125, x)
# 20, 24 and 27: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((20, 13, 8), (24, 0, 5), (27, 0, 0)):
    e.line(m, x, m+0.125, y)
# 31, 37 and 39: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((31.25, 0), (31.5, 12), (37.25, 12), (39.25, 0)):
    e.line(m, x, m+0.125, x)
save(e, 339, 26)
