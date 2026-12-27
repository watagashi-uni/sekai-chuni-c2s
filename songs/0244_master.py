"""Awake Now MASTER"""
from song import *

e = start()
# m28.25-31: transfer the wide strip inside the full parts and
# let the other hand swipe in each notch. Preserve the double
# strikes between the paired curves at m35 and the m57.5 steps.

# 2, 22 and 26: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x, y in ((2, 1, 0), (22.25, 12, 9), (26.25, 0, 3)):
    e.line(m, x, m+0.125, y)
# 8: alternate the flicks over the rests, starting on the right.
for m, x, y in ((8.25, 9, 8), (8.75, 0, 1)):
    e.line(m, x, m+0.125, y)
# 9: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(9.25, 9, 9.375, 9)
# 12: carry the right flick straight up to the next tap.
e.line(12, 11, 12.25, 12)
# 20 and 24: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((20.375, 8, 12), (24.375, 0, 0)):
    e.line(m, x, m+0.125, y)
# 45: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(45.75, 3, 46)
e.line(45.75, 8, 46, 11)
save(e, 244, 30)
