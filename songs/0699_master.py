"""Catch the Wave MASTER"""
from song import *
e = start()

# m33: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(33, 0, 33.1875, 0)
e.line(33, 9, 33.1875)
e.line(37, 0, 37.1875)
e.line(37, 9, 37.1875, 11)
e.line(41, 0, 41.1875)
e.line(41, 8, 41.1875, 7)
e.line(42, 0, 42.1875, 3)
e.line(42, 8, 42.1875)

# 1, 2 and 3: sustain the flicks over the long notes on the other side.
# Land on the next slide for that hand.
for m, x, y in ((1.75, 0, 0), (2.75, 12, 12), (3.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 10-16: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((10.5, 0, 4), (12, 0, 3), (14.5, 12, 8), (16, 12, 8)):
    e.line(m, x, m+0.25, y)
# 11 and 15: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((11, 0, 3), (11.5, 12, 9), (15, 12, 9), (15.5, 0, 3)):
    e.line(m, x, m+0.1875, y)
# 25, 34 and 38: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((25, 8, 11), (34.75, 11, 11), (38.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 36: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(36.5, 0, 36.75, 0)
# 36: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(36.75, 11, 37, 9)
save(e, 699, 27)
