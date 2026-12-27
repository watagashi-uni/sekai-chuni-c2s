"""RAD DOGS MASTER"""
from song import *

e = start()
# m57.875-59.5: one finger can stay on the flashing wide strip.
# Keep the right accents protected as it reaches under them.
# m77.140625: both brief flares are part of the last right slide.

# 29: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(29, 0, 29.1875, 4)
# 34-36 and 65: sustain the flicks over the ground notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((34, 12, 12), (35, 0, 0), (36, 11, 11), (65.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 38 and 39: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((38, 0), (39, 11)):
    e.line(m, x, m+0.25, x)
# 53: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(53.75, 5, 54, 0)
e.line(53.75, 8, 54)
# 61: open out from the paired slide releases to the next chord.
e.line(61.75, 3, 62, 0)
e.line(61.75, 11, 62, 12)
# 74: carry the right flick inwards to the next tap.
e.line(74, 11, 74.3125, 8)
save(e, 101, 30)
