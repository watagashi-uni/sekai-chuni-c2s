"""JUMPIN’ OVER ! MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 2, 4: the strip comes to rest in the middle and a trace falls on
# every eighth of the bar after it. 52, 54: they lead it out to the side.
# The hand is still down: one strip, and the flick at its end lifts it.
for m in (2, 4, 52, 54): e.follow(m, 7)

# 49: the last chord closes to the middle in the empty bar. 67-73: the
# wave that the loose traces of the ending float on.
e.outline(49.25, 8)
e.outline(70, 8)

# 19, 35 and 37: a double flick and nothing on the next eighth. Both
# hands stay up until the next pair.
e.line(19, 13, 19.25, 13); e.line(19, 2, 19.375, 6)
e.line(35, 5, 35.25, 1); e.line(35, 13, 35.25, 10)
e.line(37, 2, 37.25, 2); e.line(37, 8, 37.25, 13)

# 1 and 41: hold both flicks up to the next chord.
for m, x, y in ((1, 0, 3), (1, 11, 9), (41.375, 0, 0), (41.375, 12, 7)):
    e.line(m, x, m+0.25, y)
# 1-7 and 43: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((1.375, 11, 8), (3.375, 0, 4), (5.375, 11, 8), (7.375, 0, 4), (43.625, 0, 0)):
    e.line(m, x, m+0.25, y)
# 1, 3 and 33: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((1.75, 11, 12), (3.75, 0, 0), (33, 12, 12), (33.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 41: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(41, 0, 41.25)
e.line(41, 11, 41.25, 8)
save(e, 422, 28)
