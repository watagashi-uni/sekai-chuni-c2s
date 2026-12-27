"""フレー MASTER"""
from song import *

e = start()
# m32-33 and 36-37: the free hand follows the three ups
# while the other rides the zigzag. The lifts are 357 ms apart.
# m55-59: keep the two vibrating strips and the moving steps.
# m92-93.875: both hands hold the changing halves until the
# original release, then play the three separate ending taps.

# 15: carry the paired flicks over the gap to the two new heads.
e.line(15, 4, 15.5, 4)
e.line(15, 9, 15.5, 8)
# 18, 40 and 41: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((18.375, 0, 0), (40.75, 0, 0), (41.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 22, 59 and 82: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((22, 0, 0), (22, 11, 8), (59, 0, 5), (59, 8, 12), (82, 0, 0), (82, 8, 5)):
    e.line(m, x, m+0.25, y)
save(e, 302, 30)
