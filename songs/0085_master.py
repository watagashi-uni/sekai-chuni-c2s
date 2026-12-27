"""Leia - Remind MASTER"""
from song import *
e = start()
# 7, 48, 76-79 and 90: the next hit is only 79 ms past the
# moving tip. Keep the beat as a gold strike at its true position.
for m, x in ((7.0625, 9), (48.3125, 12), (76.9375, 12),
             (77.1875, 0), (79.4375, 0), (90.3125, 9)):
    e.kind(m, x, 'CHR')

# 91: the left up returns to its own tap exactly as the long
# right arm releases. Stay aloft through that half bar.
e.kind(91, 2, 'CHR')
e.line(91, 2, 91.5, 2)

# 15: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(15.625, 12, 15.875, 8)
# 24: alternate the flicks, starting on the right. Leave the ground
# notes to the opposite hand.
for m, x, y in ((24, 8, 11), (24.375, 3, 0), (24.75, 11, 11)):
    e.line(m, x, m+0.375, y)
# 25: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(25.875, 0, 26.125, 0)
# 60: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(60.25, 0, 60.5, 0)
e.line(60.25, 11, 60.5)
# 62: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(62.625, 8, 63, 12)
# 76 and 91: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((76, 4, 0), (91.75, 9, 11)):
    e.line(m, x, m+0.25, y)
save(e, 85, 29)
