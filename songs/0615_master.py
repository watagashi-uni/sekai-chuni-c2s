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

# m23.75: the guide ends on a flick. Lift from the strip.
e.long(23.75, 5, end=True).air = 'AIR'

# m7.125: Keep the source lifts on the original hits and releases.
e.air(7.125, 11, 'AIR')
e.air(19.875, 5, 'AUR')
e.air(31.625, 3, 'AUL')
e.air(77.75, 0, 'AUL')

# m8: carry the lifts across the gap to the next keys.
e.line(8, 0, 8.25, 1)
e.line(8, 11, 8.25, 12)
e.line(16, 0, 16.25, 0)
e.line(16, 11, 16.25, 11)

# 22, 55 and 57: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((22.875, 0, 0), (55, 0, 1), (57, 11, 12), (57.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 27: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(27.75, 11, 28, 8)
# 34: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(34, 0, 34.375, 0)
# 38, 61, 72 and 76: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((38.875, 11, 11), (61.875, 0, 0), (72.875, 8, 11), (76.875, 3, 0)):
    e.line(m, x, m+0.25, y)
# 42: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(42, 11, 42.25, 12)
# 50: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(50.8125, 4, 51, 0)
save(e, 615, 28)
