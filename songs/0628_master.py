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

# 12: keep the right hand up from the slide release to the next hold
# while the left takes the intervening tap.
e.line(12.125, 12, 12.5, 8)
# 14 and 50: carry the left-hand releases to the next hits while the
# right hand takes the offbeats.
for m, x, y in ((14.125, 0, 0), (50.125, 4, 5)):
    e.line(m, x, m+0.25, y)
# 18, 19 and 20: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((18.4375, 3, 0), (19, 9, 9), (20, 3, 3)):
    e.line(m, x, m+0.1875, y)
# 27 and 29: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((27, 3, 0), (29, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 35 and 37: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (35.25, 35.75, 37.25, 37.75):
    e.line(m, 11, m+0.25, 11)
# 45: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(45, 0, 45.1875, 3)
# 45: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(45.5, 11, 45.6875, 9)
# 53: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(53, 11, 53.25, 11)
save(e, 628, 29)
