"""ミライ MASTER"""
from song import *
e = start()
# 72.375 and 72.5: the right hand flicks outwards twice, 0.22 s apart,
# with nothing in between. Then both hands are up over a rest: down
# again on the fall that starts on the right.
e.air(72.375, 12, 'AUR')
e.line(72.5, 12, 72.75, 12)
e.line(72.5, 4, 72.875, 4)
# 1: the opening bar has one wide lift and then a short rest.
e.line(1, 8, 1.375, 8)

# 16: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(16.375, 8, 16.75, 8)
# 42 and 48-50: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((42.75, 12, 12), (48.5, 8, 12), (49.75, 12, 12), (50.75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 47: carry the left-hand flicks to the next slides while the right
# hand takes the long notes.
for m, x, y in ((47, 0, 4), (47.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 49, 50 and 53: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((49, 12), (50, 0), (53, 0)):
    e.line(m, x, m+0.25, x)
save(e, 180, 28)
