"""MOTTO!!! MASTER"""
from song import *
e = start()

# m14.625: Keep the source lifts on the original hits and releases.
e.air(14.625, 5, 'AUL')
e.air(48.25, 3, 'AUL')
e.air(49.25, 5, 'AUR')
e.air(56.25, 3, 'AUL')
e.air(57.25, 4, 'AUR')
e.air(68.625, 5, 'AUL')
e.air(47.75, 0, 'AUL')
e.air(55.75, 0, 'AUL')

# m19: carry the lifts across the gap to the next keys.
e.line(19, 0, 19.25, 0)
e.line(19, 8, 19.25, 7)
e.line(21, 0, 21.25, 5)
e.line(21, 11, 21.25, 11)
e.line(23, 0, 23.25, 5)
e.line(23, 8, 23.25, 11)
e.line(25, 0, 25.25, 0)
e.line(25, 11, 25.25, 7)

# 6, 7 and 8: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((6, 0, 1), (6.5, 3, 4), (7.5, 8, 9), (8, 11, 11), (8.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 35, 36 and 37: bring both hands in from the outer lifts to the
# narrower chord.
for m in (35.5, 36.5, 37.5):
    e.line(m, 0, m+5/24, 4)
    e.line(m, 12, m+5/24, 8)
# 39 and 41: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((39, 0), (41, 11)):
    e.line(m, x, m+0.25, x)
# 39 and 41: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((39.5, 11, 8), (41.5, 0, 4)):
    e.line(m, x, m+5/24, y)
# 42: keep the left hand up from the slide release to the next slide
# while the right takes the intervening tap.
e.line(42.75, 0, 43, 0)
save(e, 405, 27)
