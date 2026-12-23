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
save(e, 375, 28)
