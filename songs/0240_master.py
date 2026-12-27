"""踊れオーケストラ MASTER"""
from song import *
e = start()
# 37.5: the third wide pair is flicked outwards and nothing follows for
# two beats. Both hands stay up and land on the two strips at 38.
e.line(37.5, 0, 38, 5)
e.line(37.5, 9, 38, 12)
# 27.5: the right hand ends its staircase in a flick at the edge. The
# left one takes both keys at 27.75, so it stays up until its next key.
e.line(27.5, 13, 28, 12)

# 20 and 22: hold both flicks up to the next chord.
for m in (20.25, 22.25):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 12, m+0.25, 12)
# 49: carry the right slide release inwards to the next tap.
e.line(49.25, 12, 49.5, 8)
# 55 and 59: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((55.375, 4, 0), (55.375, 8, 7), (59.375, 4, 0), (59.375, 8, 12)):
    e.line(m, x, m+0.25, y)
# 65: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(65.375, 0, 65.625, 0)
save(e, 240, 28)
