"""エピローグに君はいない MASTER"""
from song import *
e = start()

# m6.4583: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(6 + 11/24, 5, 6.625)
e.line(6 + 11/24, 12, 6.625, 7)
e.line(10 + 11/24, 0, 10.625, 4)
e.line(10 + 11/24, 5, 10.625, 9)

# 5 and 9: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((5.25, 0, 0), (9.25, 9, 12)):
    e.line(m, x, m+0.125, y)
# 11: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(11, 0, 11.125, 0)
# 11: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(11.25, 9, 11.375, 12)
# 14: carry both lifts to the left in parallel across the rest.
e.line(14.75, 5, 14.875, 0)
e.line(14.75, 13, 14.875, 8)
# 27: carry the right flick straight up to the next hold.
e.line(27.75, 12, 27.875, 12)
# 28-34: bring each raised hand back on its next tap after the gap.
for m, x, y in ((28.25, 0, 0), (29.75, 0, 0), (30.25, 11, 12), (31.75, 11, 12), (32.25, 0, 0),
                (33.75, 11, 12), (34.25, 11, 11)):
    e.line(m, x, m+0.125, y)
save(e, 332, 26)
