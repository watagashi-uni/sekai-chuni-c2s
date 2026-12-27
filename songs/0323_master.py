"""快晴 MASTER"""
from song import *
e = start()
# 16 and 18: both ups land on the repeated chord.
# 20 and 75: guard the fresh tap 87 ms after the short slides.
for m, a, b in ((16.5, 0, 7), (18.5, 5, 8)):
    for x, y in ((a, 0), (b, 7)):
        e.kind(m, x, 'CHR')
        e.line(m, x, m+.25, y)
e.kind(20.5625, 11, 'CHR')
e.kind(75.5625, 5, 'CHR')

# 37 and 46: rise from both outer tips without altering
# the fan or the narrow strokes that lead into them.
e.long(47, 7).ex = True
for m, x, y in ((37, 0, 13), (46.75, 1, 11)):
    e.line(m, x, m+.25, 0)
    e.line(m, y, m+.25, 7)
# 59 and 71: the two middle ups spread to both sides.
for m, a, b in ((59.5, 3, 8), (71.5, 0, 5)):
    for x in (a, b):
        e.kind(m, x, 'CHR')
    e.line(m, a, m+.25, 0)
    e.line(m, b, m+.25, 12)
e.long(59.75, 12).ex = True

# 64-67: the free hand travels one step while the other holds.
# At 96-100 it returns to the middle after the opposite pickup.
for m, x, y in ((64.25, 8, 5), (64.75, 11, 8), (65.25, 3, 0),
                (65.75, 5, 8), (66.25, 3, 5), (66.75, 11, 13),
                (67.25, 8, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
for m, x in ((96, 0), (98, 11), (100, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.3125, 7)

# 53: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(53.875, 12, 54.125, 12)
# 54: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(54.25, 0, 54.5, 0)
# 90: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(90.5, 0, 90.75, 0)
e.line(90.5, 11, 90.75)
save(e, 323, 29)
