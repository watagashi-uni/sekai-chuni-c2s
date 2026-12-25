"""四角い地球を丸くする MASTER"""
from song import *
e = start()
# m23.125: follow the guide on the floor from the non-flick head.
e.ground()

# m11.5: the slide keeps moving left under the separate gold key.
a, b = e.long(10.875, 12), e.long(11.5, 5)
a.points.extend(b.points[1:])
a.air = b.air
e.c.longs.remove(b)
# m64/66: the two tails share one outward flick. At m81.75
# either outer hand already covers the wide trace.
for m, x, air in ((64.5, 8, 'AUR'), (66.5, 0, 'AUL')):
    e.cut(m, x)
    e.long(m, x, end=True).air = air
e.cut(81.75, 8)
save(e, 615, 28)
