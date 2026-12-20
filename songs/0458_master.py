"""抜錨 MASTER"""
from song import *
e = start()
# 8 and 62: carry both lifts into the staggered landing.
# The later full-width up lasts until the double crossing.
e.line(8.5, 0, 8+11/12, 5)
e.line(8.5, 11, 9, 12)
e.line(62.5, 0, 63)

# 40-41: there is only one strike per hand. Each trace
# enters the stationary part in 54 ms. Stay down through it
# and keep the original double lift on the first pair.
for m, x, y in ((40.5, 0, 5), (40.5, 7, 12), (41.5, 7, 12), (41.75, 5, 0)):
    e.cut(m, x)
    arm = e.long(m+1/32, y)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), x, 4, True))
e.clear(40.5, 42, ('FLK',))

# 45: fan out from the two halves of the centre tap
# and turn back on the first visible points of the curves.
e.clear(45, 45.03)
for x, y in ((5, 0), (8, 12)):
    arm = e.long(45+1/32, y)
    arm.points.insert(0, (e.t(45), x, 3, True))

# 68: the silent branch starts two ticks late inside the
# other arm. Give the fingers adjacent starts on the same
# beat and keep both original arcs from the second tick.
for arm in e.c.longs:
    if e.t(68.75) <= arm.tick <= e.t(68.75)+2:
        t = e.t(68.75)
        x = 5 if arm.tick == t else 8
        arm.points[:1] = [(t, x, 3, True), (t+2, *arm.at(t+2), False)]
save(e, 458, 29)
