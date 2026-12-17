"""惑星ループ APPEND"""
from song import *
from draft import stroke
e = start()
# 17.25: the two edge taps start headless shaking strips. Strike
# each just once with a yellow head and keep every shake and bend.
for key in (0, 12):
    e.cut(17.25, key)
    e.long(17.25, key).ex = True
# 57, 76.5 and 80.5: the stars and loops are trails, with only the
# underlying strips to play. Keep the inner taps over the curves
# at 59.25 and 67.25 where the other fingers reach them.
# 86.997: two unjudged flashes collapse into one tick as the scroll
# restarts at 77x. Draw the two outward strokes with no new heads.
for l in load_pjsk(sys.argv[1]).longs:
    if l.tick == l.last == e.t(87) - 1 and not l.head and not l.end:
        a, _, b = l.points
        e.c.crushes.append(stroke(l.tick, a[1] + a[2]/2, l.tick, b[1] + b[2]/2))
# 87.625: both holds close over the wide trace onto a stationary
# guide and open back out in two more 1/128 steps. Carry both hands
# along those positions instead of adding rubs in the middle.
assert e.clear(87.625, 87.8, ('FLK',)) == 4
for key, a, b in ((0, 3, 5), (12, 8, 8)):
    l = e.long(87.625, key, end=True)
    t = l.last
    l.points.extend([(t + 3, a, 5, False), (t + 6, b, 3, False),
                     (t + 48, b, 3, False), (t + 51, a, 5, False),
                     (t + 54, key, 4, True)])
save(e, 690, 28)
