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

# m31 and m38-41: lift off the short strips, leaving the
# other hand on the long effect throughout the bursts.
for m, x, direction in ((31.875, 5, 'AUL'), (38.25, 9, 'AUR'),
                        (38.75, 5, 'AUL'), (40.25, 9, 'AUR'),
                        (40.75, 5, 'AUL'), (41.25, 9, 'AUR')):
    e.cut(m, x)
    e.long(m, x, end=True).air = direction

# m11: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(11, 0, 'CHR')
e.line(11, 0, 11 + 5/24)
e.line(11, 9, 11 + 5/24, 8)
e.line(21.25, 3, 21 + 11/24, 1)
e.kind(21.25, 8, 'CHR')
e.line(21.25, 8, 21 + 11/24)
e.line(22.5, 3, 22 + 17/24, 0)
e.line(22.5, 11, 22 + 17/24)
e.line(26, 0, 26.25, 0)
e.line(26, 9, 26.25, 11)
save(e, 805, 27)
