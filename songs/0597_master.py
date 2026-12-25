"""その絵の名前は MASTER"""
from song import *
e = start()

# m31: keep the fan, with a single lift on each outer release.
for m, x in ((31.625, 12), (31.75, 0)):
    e.cut(m, x)
    e.long(m, x, end=True, slack=0).air = 'AIR'

# m14: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14, 0, 14.125)
e.line(14, 11, 14.125)
e.line(18, 0, 18.125)
e.line(18, 11, 18.125)
e.line(26, 0, 26.125, 7)
e.line(26, 9, 26.125)

# m42: narrow toward the walls and stay there. The right
# hand continues from the previous strip, the left strikes.
e.clear(42.125, 43.2, kinds=('FLK',))
for x, y, z in ((0, 0, 0), (9, 12, 13)):
    e.carry(42, x, (42.125, y, 4), (42.25, z, 3), (43.1875, z, 3))
save(e, 597, 26)
