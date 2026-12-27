"""Goodbye MASTER"""
from song import *
e = start()

# m15.75: carry the lifts across the gap to the next keys.
e.line(15.75, 0, 16, 5)
e.line(15.75, 11, 16, 12)
e.line(19.75, 0, 20, 5)
e.line(19.75, 11, 20, 12)
e.kind(40, 0, 'CHR')
e.line(40, 0, 40.25, 3)
e.kind(40, 9, 'CHR')
e.line(40, 9, 40.25, 9)
e.line(41, 5, 41.25, 3)
e.line(41, 12, 41.25, 9)

# 4: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(4, 0, 4.375, 0)
# 23, 27 and 35: alternate the slide releases over the rests, starting
# on the right.
for m, x, y in ((23.75, 12, 8), (27.75, 0, 0), (35.75, 12, 13)):
    e.line(m, x, m+0.25, y)
# 44: hold both flicks up to the next chord.
e.line(44, 0, 44.25, 3)
e.line(44, 9, 44.25, 9)
# 63: carry the left flick straight up to the next slide.
e.line(63.75, 0, 64, 0)
save(e, 228, 25)
