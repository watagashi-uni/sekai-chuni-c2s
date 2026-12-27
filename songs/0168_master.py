"""ダーリンダンス MASTER"""
from song import *

e = start()
# m22.875 and 23.375: the outside hand takes the next
# single swipe 196 ms later. Lift off the inside tip only.
# m29: four widening centre flicks alternate left and right.
# Each hand has 392 ms until its next lift.
for i, side in enumerate('LRL'):
    e.air(29 + i/8, 7, 'AU' + side)

# 26 and 27: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((26.875, 3, 0), (26.875, 11, None), (27.875, 1, None), (27.875, 9, 8)):
    e.line(m, x, m+0.25, y)
# 31-33 and 53-56: hold both flicks up to the next chord.
for m, x, y in ((31.75, 4, 0), (31.75, 9, 8), (33.75, 4, 0), (33.75, 9, 8), (53.75, 0, 0),
                (53.75, 12, 12), (56.75, 0, 0), (56.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 39 and 43: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((39.875, 12, 9), (43.875, 0, 3)):
    e.line(m, x, m+0.1875, y)
# 46, 50 and 61: carry the right-hand flicks to the next slides while
# the left hand takes the long notes.
for m, x in ((46.5, 12), (50.5, 12), (61.5, 11)):
    e.line(m, x, m+0.1875, x)
save(e, 168, 30)
