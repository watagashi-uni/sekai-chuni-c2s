"""Decade MASTER"""
from song import *

e = start()
# m24: the four ups travel across the field. Alternate L-R-L-R
# on their overlapping halves (472 ms per hand).
for m, x in ((24, 3), (24.25, 7)):
    e.air(m, x, 'AIR')
# m35.75 and 43.75: two full-width ups, R-L then L-R on the
# repeat. This frees the other hand for the first outside tap.
for m in (35.75, 43.75):
    e.air(m, 6, 'AIR')
# m47: the right up belongs to the wide gold tap. The left
# hand takes the moving strip and lifts at its end.
e.air(47, 12, 'AUR')
# m47.625: both slides end pointing left. Keep the outer
# lift and the right up 236 ms later on the full-width key.
# Lifting both at m47.75 would repeat the right hand too soon.

# 12: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(12.375, 0, 12.5625, 0)
# 25 and 29: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((25, 0, 3), (29, 11, 9)):
    e.line(m, x, m+0.25, y)
# 30, 62 and 66: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((30.5, 11), (30.75, 0), (62, 0), (62.25, 8), (66, 8), (66.25, 0)):
    e.line(m, x, m+0.125, x)
# 34: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(34.5, 0, 34.75, 0)
# 48: open out from the paired flicks to the next chord.
e.line(48.75, 0, 49, 0)
e.line(48.75, 8, 49, 13)
# 52: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.land_pair(52.75, 0, 8, 53, 0)
save(e, 319, 30)
