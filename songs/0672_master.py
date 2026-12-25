"""ハウトゥー世界征服 MASTER"""
from song import *
e = start()
# m0.375: follow the guide on the floor from the non-flick head.
e.ground()

# m9: slide in from the left tap as the previous hand lifts.
e.carry(9, 0, (9 + 3/384, 1, 6), (9 + 6/384, 3, 5))
# m36: only the left key flicks. The right tap follows the
# guide into the middle while the left hand plays the taps.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(36)]
e.air(36, 5, 'AUL')
e.add('TAP', 36, 11, 5)
e.follow(36, 11)
save(e, 672, 28)
