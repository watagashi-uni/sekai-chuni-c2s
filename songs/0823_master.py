"""メンタルチェンソー MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# m11.25, 15.25, 23.25, 27.25. A tap runs out to the edge along a guide with a
# trace every 1/32 and stays there: one hand, down until the last trace.
for m, key in ((11.25, 13), (15.25, 2), (23.25, 2), (27.25, 13)):
    e.follow(m, 8)
    e.drop(m + .09375, key)

# m37.375, 64.375. Both hands move right along a guide each, from the strip's
# end and from a tap, into the next pair of strips.
for m in (37.375, 64.375):
    e.carry(m, 8, (m + .0625, 8, 5), (m + .125, 11, 5))
    e.follow(m, 2)

# m31.875, 33.875, 35.875, 83.875. A broad tap with two narrower traces 20 and
# 40 ms behind it, all in one place: a wedge to look at, one stroke.
for m in (31.875, 33.875, 35.875, 83.875): e.clear(m + .01, m + .035)
# m77.875, 79.875, 81.875. The same wedge runs on into a strip. The tap opens
# the strip, which narrows as fast as the wedge does.
for m, x in ((77.875, 5), (79.875, 0), (81.875, 5)):
    e.cut(m, x + 5)
    e.clear(m + .01, m + .02)
    l = e.long(m + .03125, 5)
    l.points[0] = (e.t(m), x, 11, True)
    l.ex = True
# m85.875. The left hand's strip ends at the edge and flicks off, the right one
# strikes the full width. The wedge behind it is the same again.
e.clear(85.875, 85.91)
e.long(85.875, 2, end=True).air = 'AUL'
e.add('CHR', 85.875, 5, 11)

# m87.6875, 89.6875, 91.6875, 93.6875. The left strip ends on the corner where
# the right one starts, both struck in PJSK, as at m5.6875. One key less keeps
# them two.
for m, key in ((87.6875, 5), (89.6875, 10), (91.6875, 5), (93.6875, 10)):
    l = e.long(m, key, end=True)
    t, x, w, _ = l.points[-1]
    l.points[-1:] = [(t - 2, x, w, False), (t, x + (key > 8), w - 1, True)]

# m86.75. A HA and a question mark on the two holds. The draft draws the first
# and leaves only bars of the second.
e.c.crushes = [z for z in e.c.crushes if not (e.t(86.75) <= z.tick < e.t(86.875) and z.cell >= 8.5)]
e.draw((86.8385, 9.3), (86.849, 10.2), (86.8594, 12), (86.849, 13.8), (86.8385, 14.6), (86.825, 13.7), (86.8125, 12), (86.7969, 12), color='BLK')
e.draw((86.7656, 12), (86.7734, 10.3), (86.7812, 12), (86.7734, 13.7), (86.7656, 12), color='BLK')

# AIR lines, always from PJSK's own flicks to that hand's next key.
# m12.75, 24.75, 31.25, 33.25, 35.25, 37.75, 64.75, 78.75, 80.75, 95.875: two
# strips sway side by side and both hands fly off. m17, 29: the hands slide in
# turn, each waits in the air for its own strip. m19: both cross back.
for m, x, m2, y in ((12.75, 3, 13, 2), (12.75, 10, 13, 10), (24.75, 5, 25, 6), (24.75, 12, 25, 14),
                    (17.125, 2, 17.375, 2), (17.5, 13, 17.75, 13), (19.25, 2, 19.5, 2), (19.25, 13, 19.5, 9),
                    (29.125, 13, 29.375, 13), (29.5, 2, 29.75, 2),
                    (31.25, 2, 31.5, 5), (31.25, 9, 31.5, 13), (33.25, 6, 33.5, 2), (33.25, 13, 33.5, 10),
                    (35.25, 2, 35.5, 5), (35.25, 9, 35.5, 13), (37.75, 8, 38, 2), (37.75, 13, 38, 8),
                    (64.75, 3, 65, 8), (64.75, 10, 65, 13), (78.75, 2, 79, 6), (78.75, 8, 79, 13),
                    (80.75, 8, 81, 2), (80.75, 14, 81, 10), (85.625, 14, 85.875, 10),
                    (95.875, 4, 96.125, 6), (95.875, 11, 96.1875, 10)):
    e.line(m, x, m2, y)
save(e, 823, 30)
