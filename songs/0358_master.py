"""心做し MASTER"""
from song import *
e = start()

# m20: carry the lifts across the gap to the next keys.
e.line(20, 0, 20.125, 5)
e.line(20, 7, 20.125, 12)
e.line(22, 5, 22.125, 5)
e.line(22, 12, 22.125, 12)
e.line(24, 5, 24.125, 5)
e.line(30, 0, 30.125, 5)
e.kind(30, 7, 'CHR')
e.line(30, 7, 30.125, 12)

# 7: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(7.75, 0, 8, 0)
# 8 and 12: sustain the flicks over the long notes on the other side.
# Land on the next slide for that hand.
for m, x in ((8.25, 0), (8.75, 12), (12.25, 12), (12.75, 0)):
    e.line(m, x, m+0.125, x)
# 10 and 14: alternate the flicks over the rests, starting on the
# right.
for m, x in ((10.75, 12), (14.75, 0)):
    e.line(m, x, m+0.125, x)
# 22 and 25: keep both hands up from the releases to the next pair of
# hits.
for m, x, y in ((22.75, 0, 5), (22.75, 12, 12), (25.375, 5, 5), (25.375, 8, 11)):
    e.line(m, x, m+0.25, y)
# 26: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(26.875, 8, 27.125, 8)
# 31: keep both hands up from the slide releases to the next pair of
# hits.
e.line(31.5, 0, 31.625, 5)
e.line(31.5, 11, 31.625, 11)
save(e, 358, 26)
