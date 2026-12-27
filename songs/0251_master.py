"""フロイライン＝ビブリォチカ MASTER"""
from song import *
e = start()
# m3.625 and 45.875. One hand has the widening strip while
# the other flicks three times. Lift on one and three, 324 ms
# apart. Both hands lift on the third hit.
e.air(3.625, 9, 'AUR')
e.air(45.875, 6, 'AUL')

# m47.875 and 49.875. The same rhythm now has two taps in
# the gaps. Mirror the first and last lifts, leaving the
# middle flick down so the other hand can play both taps.
e.air(47.875, 13, 'AUR')
e.air(49.875, 2, 'AUL')
e.air(50, 4, '')

# m97.25. Keep the middle double on the ground for the paired
# lift 162 ms later. Keep the waves through the long closing
# braid from 102.708 to the outward release.

# 7 and 11: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m in (7.875, 11.875):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25)
# 24 and 37: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((24.625, 8, 13), (37.625, 0, 0)):
    e.line(m, x, m+0.25, y)
# 31: carry the right flick straight up to the next slide.
e.line(31.875, 8, 32.125, 11)
# 54: carry both flicks to the left in parallel across the rest.
e.line(54.125, 0, 54.375, 0)
e.line(54.125, 8, 54.375, 7)
# 75: keep both hands up from the slide releases to the next pair of
# hits.
e.line(75.375, 0, 75.625, 0)
e.line(75.375, 8, 75.625, 8)
# 88: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(88.375, 8, 88.625, 13)
save(e, 251, 31)
