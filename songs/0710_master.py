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
save(e, 710, 28)
