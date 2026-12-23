"""古書屋敷殺人事件 MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 15.6-16: four flicks in the middle, 0.21 s apart, right and left in
# turn, with a tap at the wall for the other hand: each hand lifts on every
# second one. The draft keeps only the last.
for m, way in ((15.625, 'AUR'), (15.75, 'AUL'), (15.875, 'AUR')): e.air(m, 8, way)

# 32.5-33: the sweep to the left wall and back ends in a flick.
e.air(33, 13, 'AUR')

# 33, 37, 41 and 45: the hands draw loops in turn, one on the left and one
# on the right, and each taps the middle while the other is out. The next
# loop starts where the last one ends: as one strip its struck heads would
# be gone. The tail stops a key short of the other hand's head.
for m, left in ((33.25, 1), (33.5, 0), (33.75, 1), (37.25, 0), (37.5, 1), (41.25, 0), (41.5, 1), (41.75, 0), (45.25, 1), (45.5, 0), (45.75, 1)):
    e.long(m, 5 if left else 10, end=True).points[-1] = (e.t(m), 4 if left else 9, 3, True)

# 57.2 and 59.2: one hand slides from the middle round the field, the
# other is flicked off the wall and has nothing until that slide ends.
e.line(57.1875, 2, 57.75, 2)
e.line(59.1875, 14, 59.75, 14)

# 68.4: both slides end on a guide that leads back with a trace on each
# 24th. No hand leaves the floor: the two strips go on.
e.follow(68.375, 8); e.follow(68.375, 13)
save(e, 436, 28)
