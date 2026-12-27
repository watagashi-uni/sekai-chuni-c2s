"""徳川カップヌードル禁止令 MASTER"""
from song import *
e = start()
# m20. The question marks are cut out between playable
# strips. Keep both. At m27-28 and 63-64 the letter strokes
# are also the actual holds. Keep every step and change of
# width, including the accelerating shakes in m32-35 and 62.

# m65.125. The gold left flicks grow from half width to
# full. Alternate hands from right to left, with 337 ms
# between lifts of the same hand. The release at 65 is left.
# m66. All thirteen sixteenths are genuine leftward hits.
# Both hands need to alternate on the ground at 84 ms per
# hit. Lift only on the last, with no plates on side flicks.
for i in range(1, 8):
    e.air(65+i/8, 10, 'AUL')

# m90.5. Right-left-right would repeat right in 169 ms.
# Leave the first hit down and lift on the closing two.

# 17: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(17.5, 13, 18, 12)
# 27: carry the right flick outwards to the next slide.
e.line(27.375, 8, 27.625, 12)
# 31: carry the paired flicks over the gap to the two new heads.
e.line(31.75, 0, 32, 4)
e.line(31.75, 8, 32, 11)
# 51 and 74: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((51.75, 0, None), (51.75, 8, 13), (74.75, 0, 0), (74.75, 8, None)):
    e.line(m, x, m+0.25, y)
# 54-57: sustain the slide releases over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((54.25, 9, 9), (54.75, 9, 9), (55.25, 9, 9), (56.25, 4, 3), (56.75, 3, 1),
                (57.25, 1, 0)):
    e.line(m, x, m+0.25, y)

# 35: the eight critical shakers double in speed to one
# every 84 ms. Give the first pair the same gold heads as
# the six whose keys the returning hand can catch early.
e.long(35, 11).ex = True
e.long(35.0625, 1).ex = True
save(e, 234, 31)
