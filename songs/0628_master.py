"""モニタリング MASTER"""
from song import *
e = start()
# 43-44: both guides leave an ordinary tap. Follow the four
# traces on the floor, out to the edge and back to the
# starting panels, while the other hand keeps its taps.
e.c.lines.clear()
for m, y in ((43, 11), (44, 0)):
    e.cut(m, 5)
    e.cut(m+.25, 5)
    e.slide((m, 5, 6), (m+1/16, 8 if y else 3, 5), (m+.125, y, 5),
            (m+3/16, 8 if y else 3, 5), (m+.25, 5, 6))

# 64-65: the critical guides only lead into the next strip.
# Drop their broken pieces. The middle trace of each run is
# part of the same quick swipe out of the previous tail.
e.c.crushes.clear()
for m, x, way in ((64+23/24, 3, 'L'), (65+11/24, 11, 'R')):
    n = e.note(m, x)
    n.kind, n.flick = 'FLK', way
e.long(65.5, 12).ex = True

# 38: one arm goes to each edge from the wide shared head.
for arm in e.c.longs:
    if arm.tick == e.t(38.5):
        x = 4 if arm.points[-1][1] == 0 else 8
        arm.points[:1] = [(arm.tick, x, 4, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 62: the right hand flicks out on every eighth while the
# left one keeps the gold centre. The draft kept two of four.
e.air(62, 13, 'AUR')
e.air(62.125, 13, 'AUR')

# 38-39: both ends lift over the gap onto the next pair.
for x, y in ((0, 3), (12, 7)):
    e.line(38.75, x, 39, y)
# 15, 21 and 39: the free hand goes up from the centre and
# down on the entrance of the next strip or tap.
e.line(15, 7, 15.25, 11)
e.line(21, 8, 21.25, 11)
e.line(39, 7, 39.25, 11)
save(e, 628, 29)
