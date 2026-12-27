"""ハロ／ハワユ MASTER"""
from song import *
e = start()

# m25.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(25.25, 0, 'CHR')
e.line(25.25, 0, 25 + 11/24, 0)
e.kind(25.25, 12, 'CHR')
e.line(25.25, 12, 25 + 11/24)
e.kind(27.5, 0, 'CHR')
e.line(27.5, 0, 27 + 17/24)
e.kind(27.5, 12, 'CHR')
e.line(27.5, 12, 27 + 17/24, 7)
e.kind(30.25, 0, 'CHR')
e.line(30.25, 0, 30 + 11/24)
e.kind(30.25, 12, 'CHR')
e.line(30.25, 12, 30 + 11/24, 7)

# 25: open out from the paired flicks to the next chord.
e.line(25.125, 4, 25.25, 0)
e.line(25.125, 8, 25.25, 12)
# 29, 50 and 51: alternate the slide releases over the rests, starting
# on the left.
for m, x, y in ((29.375, 0, 1), (50.5, 12, 12), (51, 0, 0)):
    e.line(m, x, m+0.125, y)
# 32: carry the left slide release straight up to the next tap.
e.line(32.875, 5, 33, 5)
# 38: carry the left slide release straight up to the next tap.
e.line(38, 1, 38+5/24, 0)
# 40: bring both hands in from the outer releases to the narrower
# chord.
e.line(40+23/24, 0, 41.25, 4)
e.line(40+23/24, 12, 41.25, 9)
# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43, 0, 43.125, 0)
save(e, 66, 27)
