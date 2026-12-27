"""39 MASTER"""
from song import *
e = start()
# 7: the tap goes up with the zigzag, both hands open to
# the sides. 23 and 45: the free hand stays up while the
# other traces the long arc, then starts its own slide.
e.kind(7.625, 8, 'CHR')
e.line(7.625, 4, 8, 0)
e.line(7.625, 8, 8, 11)
for m, x, b, y in ((23.25, 0, 23.75, 4), (45.25, 7, 46.25, 12)):
    e.long(b, y).ex = True
    e.line(m, x, b, y)

# 31-39: match the two real ups in each break to their
# two landing lanes. Keep all the strokes of the figure at 39.
for m, x in ((31.875, 5), (33.875, 7), (34.625, 12),
             (38.625, 0), (38.625, 12)):
    e.kind(m, x, 'CHR')
for m, x in ((32.125, 4), (34.125, 0), (34.875, 7)):
    e.long(m, x).ex = True
for m, a, b, x, y in ((31.875, 0, 5, 4, 12), (32.875, 4, 8, 0, 12),
                       (33.875, 7, 12, 0, 7), (34.625, 0, 12, 0, 7),
                       (35.875, 7, 12, 0, 7), (38.625, 0, 12, 4, 8),
                       (39.25, 3, 11, 0, 12)):
    e.line(m, a, m+.25, x)
    e.line(m, b, m+.25, y)

# 48: reopen from the paired release to the slide and tap.
e.long(49.25, 0).ex = True
e.line(48.75, 0, 49.25, 0)
e.line(48.75, 5, 49.25, 12)

# 21, 59 and 88: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((21.5, 0, 0), (59, 0, 0), (88, 9, 12)):
    e.line(m, x, m+0.25, y)
# 37: carry the paired slide releases over the gap to the two new
# heads.
e.line(37.75, 0, 38.125, 0)
e.line(37.75, 11, 38.125, 12)
# 59: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(59.25, 12, 59.5, 12)
# 69: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(69.625, 3, 69.875, 5)
e.line(69.625, 11, 69.875)
save(e, 331, 29)
