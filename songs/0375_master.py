"""星を繋ぐ MASTER"""
from song import *
e = start()
# 53.375 and 57.375: the last of four strips is flicked at its end like
# the three before it. The draft took that lift out because the other
# hand goes up 0.17 s later.
e.long(53.625, 14, end=True).air = 'AIR'
e.long(57.625, 1, end=True).air = 'AIR'

# 51.75 and 55.875: a phrase ends in a double lift. The next pair is on
# the right, so both hands stay up and go over together.
for m, end in ((51.75, 52), (55.875, 56.25)):
    e.line(m, 1, end, 7)
    e.line(m, 8, end, 14)
# 60.875: the four wide pairs end in a double lift and half a bar of
# nothing. Each hand comes down on its first key of the run.
e.line(60.875, 2, 61.375, 5)
e.line(60.875, 12, 61.4375, 7)
l = next(l for l in e.c.lines if l.points[-1][0] == e.t(61.375))
l.points[-1] = (e.t(61.375), 4, 3, *l.points[-1][3:])

# 19, 41 and 42: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((19.875, 4, 0), (19.875, 8, 12), (41.875, 0, 0), (41.875, 13, 13), (42.875, 0, 0),
                (42.875, 13, 13)):
    e.line(m, x, m+0.25, y)
# 22 and 24: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((22, 0), (24, 13)):
    e.line(m, x, m+0.375, x)
# 22, 24 and 63: alternate the flicks over the rests, starting on the
# left.
for m, x, y in ((22.5, 0, 0), (24.5, 13, 13), (63.125, 0, 5), (63.375, 11, 8)):
    e.line(m, x, m+0.25, y)
# 34: carry the right slide release straight up to the next slide.
e.line(34.875, 13, 35.25, 12)
save(e, 375, 28)
