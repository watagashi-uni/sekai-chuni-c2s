"""フューチャー・イヴ MASTER"""
from song import *
e = start()
# m53.625 already alternates hands on a centre flick and a wide
# reply. Keep that same gesture in the mirror at 54.375 and in
# both gold phrases at 96.5 and 97.25. The hand on the narrow hit
# can take the next outside tap after the other hand flicks back.
e.air(54.375, 7, 'AUL')
e.air(96.5, 8, 'AUL')
e.air(97.25, 7, 'AUR')

# m106-107. The overlapping shakes, then the last step to the
# left, are three separate slides. Keep the new gold heads after
# the right slide sweeps across them.

# 25: open out from the paired flicks to the next chord.
e.line(25.125, 0, 25.375, 0)
e.line(25.125, 8, 25.375, 12)
# 47 and 48: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((47.375, 8, 8), (48.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 59: carry the left slide release straight up to the next tap.
e.line(59.375, 0, 59.625, 0)
# 61: keep both hands up from the flicks to the next pair of hits.
e.line(61.375, 4, 61.625, 5)
e.line(61.375, 8, 61.625, 12)
# 87: hold both flicks up to the next chord.
e.line(87.625, 5, 88, 0)
e.line(87.625, 8, 88, 8)
# 104: sustain the central flick over the rest and land on the tap.
e.line(104.25, 0, 104.5, 4)
# 105 and 113: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((105.25, 0, 0), (105.25, 8, None), (113.25, 0, None), (113.25, 8, 11)):
    e.line(m, x, m+0.25, y)
save(e, 273, 32)
