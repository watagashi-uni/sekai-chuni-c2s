"""ありのままのストーリーを MASTER"""
from song import *
e = start()

# m56-57: the zero-length strip and its up trace are one hit.
for m in (56.875, 57.375):
    e.cut(m, 12)
    e.air(m, 13)

# m6.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(6.75, 0, 7, 0)
e.line(6.75, 8, 7, 12)
e.line(8.75, 0, 9, 0)
e.kind(8.75, 12, 'CHR')
e.line(8.75, 12, 9, 12)
e.kind(10.75, 0, 'CHR')
e.line(10.75, 0, 11)
e.line(10.75, 12, 11)
e.line(32.75, 5, 33, 5)
e.line(32.75, 12, 33, 11)
e.line(33.75, 0, 34, 0)
e.line(33.75, 5, 34, 5)

# m67.6875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(67.6875, 12, 'CHR')

# 40-43: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((40.75, 12, 12), (41.25, 12, 8), (42.75, 0, 0), (43.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 41 and 43: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((41.75, 12, 11), (43.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 50 and 52: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((50.25, 12), (50.5, 0), (52.25, 0), (52.5, 12)):
    e.line(m, x, m+0.25, x)
# 68, 70 and 72: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((68.375, 12), (68.875, 0), (70.375, 0), (70.875, 12), (72.375, 12), (72.875, 0)):
    e.line(m, x, m+0.25, x)
save(e, 635, 28)
