"""からくりピエロ MASTER"""
from song import *
e = start()

# m8: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8, 0, 8 + 5/24, 5)
e.line(8, 12, 8 + 5/24)
e.line(9, 0, 9 + 5/24)
e.line(9, 7, 9 + 5/24, 7)
e.line(10, 5, 10 + 5/24, 5)
e.line(10, 12, 10 + 5/24)
e.line(12, 0, 12 + 5/24)
e.line(12, 8, 12 + 5/24, 12)
e.line(13, 5, 13 + 5/24, 0)
e.line(13, 12, 13 + 5/24)
e.line(14, 0, 14 + 5/24)
e.line(14, 7, 14 + 5/24, 12)

# 4 and 6: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((4.75, 4, 0), (6.75, 8, 12)):
    e.line(m, x, m+0.125, y)
# 23: sustain the central flick over the rest and land on the tap.
e.line(23.75, 4, 24, 7)
# 27 and 43: carry the left flicks across the gaps to the next taps.
for m, x, y in ((27.625, 4, 0), (43.625, 0, 0)):
    e.line(m, x, m+0.125, y)
# 29 and 45: carry the left flicks across the gaps to the next taps.
for m, x, y in ((29.875, 0, 0), (45.75, 3, 0)):
    e.line(m, x, m+0.125, y)
# 45: carry the right slide release inwards to the next tap.
e.line(45.625, 12, 45.75, 9)
save(e, 147, 27)
