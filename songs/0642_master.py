"""このまんまでいこう MASTER"""
from song import *
e = start()
# m61.25: follow the guide on the floor from the non-flick head.
e.ground()

# m64.75: lift from the closing strip for the central up trace.
for m in (64.75,):
    e.cut(m, 4)
    e.long(m, 4, end=True).air = 'AIR'

# m4.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.25, 0, 'CHR')
e.line(4.25, 0, 4.5)
e.kind(4.25, 8, 'CHR')
e.line(4.25, 8, 4.5, 12)
e.kind(8.25, 0, 'CHR')
e.line(8.25, 0, 8.5, 0)
e.kind(8.25, 5, 'CHR')
e.line(8.25, 5, 8.5)
e.line(15.75, 0, 16, 3)
e.line(15.75, 11, 16, 9)

# m2.1875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(2.1875, 5, 'CHR')
e.kind(6.1875, 3, 'CHR')
e.kind(16.5625, 8, 'CHR')
e.kind(28.6875, 9, 'CHR')
e.kind(66.1875, 5, 'CHR')
e.kind(67.3125, 12, 'CHR')
e.kind(67.625, 7, 'CHR')

# 25, 26 and 27: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x in ((25.25, 0), (26.25, 12), (27.25, 0)):
    e.line(m, x, m+0.5, x)
# 37: carry the right-hand flicks to the next taps while the left hand
# takes the offbeats.
for m, x, y in ((37.25, 11, 12), (37.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 38: carry the left-hand slide releases to the next slides while the
# right hand takes the offbeats.
for m in (38.25, 38.75):
    e.line(m, 0, m+0.25, 4)
# 50: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(50.75, 8, 51.125, 8)
# 61: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(61, 0, 61.25)
e.line(61, 11, 61.25, 12)
# 70: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(70.75, 8, 71, 7)

# 1, 5, 20, 65 and 66: follow the short guide into each held shape.
# Keep the other tap and the shake after the pickup.
for m, x, y in ((1.875, 0, 5), (5.875, 4, 1), (20.625, 0, 5), (65.875, 0, 3), (66.875, 7, 12)):
    e.lead_in(m, x, 6, y)
save(e, 642, 28)
