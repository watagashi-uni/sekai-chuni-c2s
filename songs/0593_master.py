"""クリスタルスノウ MASTER"""
from song import *
e = start()
# m16.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17: the guide ends on a flick. Lift from the strip.
e.long(17, 5, end=True).air = 'AIR'

# m14: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14, 0, 14.25, 4)
e.kind(14, 11, 'CHR')
e.line(14, 11, 14.25, 8)
e.line(20.75, 3, 21, 1)
e.line(20.75, 11, 21, 9)
e.line(28.75, 0, 29, 4)
e.line(28.75, 7, 29, 8)
e.line(40.25, 0, 40.5)
e.line(40.25, 11, 40.5)

# m4: stay on the right strip through the inward turn
# while the other hand keeps the long left curve.
e.follow(4.5, 12)
save(e, 593, 26)
