"""Packaged MASTER"""
from song import *
e = start()

# m17: carry the lifts across the gap to the next keys.
e.line(17, 0, 17.25, 5)
e.line(17, 9, 17.25, 12)
e.line(24.25, 0, 24.5, 0)
e.line(24.25, 8, 24.5, 12)
e.line(33, 0, 33.25, 0)
e.line(33, 9, 33.25, 8)
e.line(49, 0, 49.25, 3)
e.line(49, 8, 49.25, 9)

# 9-16: sustain the flicks over the offbeats on the other side. Land on
# the next hit for that hand.
for m, x, y in ((9.25, 11, 11), (9.75, 11, 11), (11.25, 0, 0), (11.75, 0, 0), (13.25, 11, 11),
                (14.25, 0, 0), (15.75, 11, 12), (16.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 10 and 12: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((10.25, 11), (12.25, 0)):
    e.line(m, x, m+0.25, x)
# 10: carry the right flick straight up to the next tap.
e.line(10.75, 11, 11, 12)
# 14, 15 and 16: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((14.75, 0, 4), (15.25, 11, 8), (16.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 42 and 44: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((42.75, 0, 0), (44.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 57: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(57, 1, 57.25, 3)
# 61: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(61, 1, 61.25, 3)
save(e, 604, 26)
