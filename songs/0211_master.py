"""イフ MASTER"""
from song import *
e = start()

# m33: Keep the source lifts on the original hits and releases.
e.air(33, 0, 'AIR')
e.air(33.125, 0, 'AIR')
e.air(33.25, 0, 'AIR')
e.air(33.625, 5, 'AUL')

# m37.375: carry the lifts across the gap to the next keys.
e.kind(37.375, 4, 'CHR')
e.line(37.375, 4, 37.625, 11)

# 21: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(21.75, 0, 22, 0)
# 25: keep the right hand up from the hold release to the next slide
# while the left follows the long note.
e.line(25, 11, 25.25, 8)
# 34 and 42: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((34, 8, 8), (42, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 211, 27)
