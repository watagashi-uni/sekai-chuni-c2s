"""きのせい MASTER"""
from song import *
e = start()
# m16: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m16: the nested guides widen a single held path.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(16.09375)]
# m17/21: the hands stay on the opening branches. Use the
# extra strip's release for the up trace at the junction.
for m, start, x in ((17.875, 17.625, 11), (21.875, 21.75, 11)):
    e.clear(m, m + 4/384, kinds=('FLK',))
    e.long(start, x).air = 'AIR'
# m20/31: lift off the strip for the up trace.
for m, x in ((20.75, 4), (31.625, 0)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'
# m27: the right tail catches the first wide trace.
# Swipe the four remaining traces towards the left.
e.cut(27.625, 12)
save(e, 805, 27)
