"""空に免じて MASTER"""
from song import *
e = start()
# m5.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m12: the right hold ends beside a separate centre tap.
# Start the curving guide on that tap and lift at the left
# edge while the other hand plays the rising staircase.
h = e.long(12.25, 9)
bend = [p for p in h.points if p[0] > e.t(13)]
h.points = h.points[:2]
e.cut(12.5, 7)
e.c.longs.append(Long('SLD', [(e.t(12.5), 7, 2, True),
                              (e.t(13), 7, 2, True)] + bend, air='AIR'))

# m27.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(27.5, 0, 27.625)
e.line(27.5, 8, 27.625, 8)
e.kind(29, 3, 'CHR')
e.line(29, 3, 29.125, 5)
e.kind(29, 11, 'CHR')
e.line(29, 11, 29.125)
e.line(30, 3, 30.125, 5)

# 13: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(13.5, 0, 13.75, 1)
# 24: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(24.5, 0, 24.625)
e.line(24.5, 9, 24.625, 8)
# 25: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(25.5, 11, 25.625, 11)
# 31: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(31.75, 0, 31.875, 3)

# 7, 9 and 11: hold the three zero-length pickups along the
# stationary guides as in the surrounding phrase. Only these
# tips lift. Keep the neighbouring leftward sweep at 9.5.
for m, x in ((7.25, 1), (9.25, 7), (11.25, 0)): e.guide_up(m, x, m+.25)

# 32: the side up traces exchange hands over the broad
# strip. Right lands on the tap after the first flash,
# left on the arm which joins the strip at 32.5.
e.kind(32, 9, 'CHR')
e.line(32, 9, 32.125, 7)
e.kind(32.25, 0, 'CHR')
e.line(32.25, 0, 32.375, 0)

# 3.984 and 35.25: follow the short guides from the right and left
# pickups into the narrow middle strip and the short hold.
for m, x, y in ((3.984375, 9, 7), (35.25, 0, 3)):
    e.lead_in(m, x, 6, y)
save(e, 803, 25)
