"""ドラマツルギー MASTER"""
from song import *
e = start()
# 38: lift off the full-width accent into the central gold
# pickup. The right hand starts its own slide at the landing.
e.line(38.5, 8, 39, 7)

# 56: two staggered lifts per hand, each moving one panel
# right. Land on each hand's own last swipe, preserving all four
# attacks and the uneven spacing of the last two.
for m, x, b, y in ((56, 1, 56.5625, 6), (56.28125, 10, 56.875, 14)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)

# 1: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(1, 13, 1.1875, 11)
# 2-7: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((2, 13, 11), (3, 0, 3), (4, 0, 3), (5, 13, 11), (6, 8, 12), (7, 5, 3)):
    e.line(m, x, m+0.1875, y)
# 7: keep the left hand up from the slide release to the next tap while
# the right follows the long note.
e.line(7.875, 5, 8.125, 0)
# 10: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(10.75, 0, 11, 3)
e.line(10.75, 12, 11)
# 28: open out from the paired slide releases to the next chord.
e.line(28.875, 5, 29.125, 0)
e.line(28.875, 8, 29.125, 13)
# 49: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(49.875, 12, 50.125, 12)
save(e, 91, 29)
