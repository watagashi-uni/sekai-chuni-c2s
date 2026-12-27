"""Nyanyanyanyanyanyanya! MASTER"""
from song import *
from draft import trail
e = start()

# 2.5, 2.75: four plain traces along each stationary guide.
# The second is wider but still covers the original keys. Hold
# from the first trace, with no separate flick on the pickup.
for m, x in ((2.5, 5), (2.75, 8)):
    e.cut(m, x)
    l = e.long(m + 1/32, x)
    l.points[0] = (e.t(m), x, 3, True)

# 20.75: take the three ups left, right, left so the right is
# ready for its slide at 21. At 37.75 and 37.875 the centre
# up switches hands as the other takes the outer tap.
e.air(20.75, 9)
e.air(37.75, 6)
# 28.75: the second arm starts on the first one's stationary
# section. Protect the shared strike before they split.
e.long(28.75, 7).ex = True
# 40.875: lift on both sides, then right lifts again at 41.125.
e.long(40.75, 9).air = 'AIR'
# 62, 66: the two broad side flicks alternate hands. Keep
# the short holds on either side of each pair separate.
e.air(62, 10, 'AUR')
e.air(66, 4, 'AUL')

# 66.5-67: two taps lead the crossing guides out and back.
# The hands share one trace each time they pass through the
# middle. Offset the two steps by a key so neither path steals
# the other's continuation. Stop playing on the last traces.
e.clear(66.5, 67 + 1/384)
for x in (0, 11):
    e.glide(5, *((66.5 + i/8, abs(x - a)) for i, a in enumerate((0, 5, 11, 5, 0))), ex=x == 11)
# Both guides taper for one more bar after the last hit.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(66.5):
        e.c.crushes.extend(trail(Long('GUIDE', g.points[-2:], ex=g.ex)))

# 47, 51 and 57: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((47, 0, 3), (51, 11, 8), (57.125, 0, 0)):
    e.line(m, x, m+0.1875, y)

# 12.75: start with the left on the first double, then lift right and
# left on the next two beats as the right slide starts.
e.air(12.75, 0)
save(e, 713, 31)
