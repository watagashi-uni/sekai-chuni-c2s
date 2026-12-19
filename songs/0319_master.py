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
save(e, 319, 30)
