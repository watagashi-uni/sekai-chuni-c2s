"""上弦の月 MASTER"""
from song import *
e = start()
e.flow()

# m2-3: each zigzag stays under one hand while the other taps.
e.follow(2, 3)
e.follow(3, 11)

# m12.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(12.75, 0, 12.875, 0)
# 13.75: land on the left edge, already in place for the two left
# flicks on the next chords.
e.line(13.75, 3, 13.875, 0)
e.line(14.75, 7, 14.875, 13)

# m37.9375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(37.9375, 5, 'CHR')

# 16, 31 and 32: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((16, 0, 4), (16, 8, 12), (31.75, 0, 0), (31.75, 11, 7), (32.5, 0, 1), (32.5, 8, 9)):
    e.line(m, x, m+0.125, y)
# 17 and 21: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((17, 0, 0), (17.25, 9, 12), (21, 11, 12), (21.25, 0, 0)):
    e.line(m, x, m+0.125, y)
# 24: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(24, 13, 24.25, 13)
# 32: hold both flicks up to the next chord.
e.line(32.6875, 0, 32.875, 0)
e.line(32.6875, 8, 32.875, 9)
# 33 and 40: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m in (33.25, 40.375):
    e.line(m, 0, m+0.125, 0)
# 34 and 35: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((34.25, 0, 3), (34.75, 0, 4), (35.25, 9, 9), (35.75, 9, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 658, 28)
