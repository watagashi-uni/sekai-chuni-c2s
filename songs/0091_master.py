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
save(e, 91, 29)
