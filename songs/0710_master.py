"""ヘッジホッグ MASTER"""
from song import *
e = start()
# m80: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m20: three taps slide to short holds. The last destination
# is already held by the right hand through the paired lift.
e.drop(20 + 200/384, 8)
e.cut(20.75, 8)
e.long(19.875, 8).air = 'AIR'
for m, x, y, w in ((20, 0, 5, 4), (20.25, 1, 7, 5)):
    e.carry(m, x, (m + 8/384, y, w))

# m58: Keep the first and last paired lifts as the chords widen.
e.air(58, 1, 'AIR')
e.air(58, 12, 'AIR')

# m12.75: carry the lifts across the gap to the next keys.
e.kind(12.75, 4, 'CHR')
e.line(12.75, 4, 13, 0)
e.line(12.75, 8, 13, 12)
e.kind(20.75, 1, 'CHR')
e.line(20.75, 1, 21, 1)
e.line(20.75, 8, 21, 5)
e.line(33.875, 0, 34.125, 0)
e.line(33.875, 9, 34.125, 9)

# m61.2708: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(61 + 104/384, 5).ex = True
e.long(69 + 104/384, 5).ex = True
save(e, 710, 28)
