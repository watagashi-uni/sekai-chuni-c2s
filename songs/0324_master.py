"""箱庭のコラル MASTER"""
from song import *
e = start()

# m30.875: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(30.875, 0, 'CHR')
e.line(30.875, 0, 31.125, 0)
e.kind(30.875, 8, 'CHR')
e.line(30.875, 8, 31.125, 7)
e.line(31.875, 0, 32.125, 0)
e.line(31.875, 12, 32.125)
e.kind(32.875, 5, 'CHR')
e.line(32.875, 5, 33.125)
e.kind(32.875, 12, 'CHR')
e.line(32.875, 12, 33.125, 12)
e.kind(33.875, 0, 'CHR')
e.line(33.875, 0, 34.125, 0)
e.kind(33.875, 7, 'CHR')
e.line(33.875, 7, 34.125)

# 10, 14 and 65: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x, y in ((10.25, 12, 12), (14.25, 12, 12), (65.875, 12, 8)):
    e.line(m, x, m+0.25, y)
# 27: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(27.5, 11, 27.6875, 11)
# 39: keep both hands up from the slide releases to the next pair of
# hits.
e.line(39.125, 5, 39.375, 0)
e.line(39.125, 8, 39.375, 7)
# 44, 45 and 63: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((44.75, 0, 0), (45.75, 11, 12), (63.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 64: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(64.75, 11, 64.9375, 12)
save(e, 324, 27)
