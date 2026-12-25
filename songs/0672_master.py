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

# m46.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(46.625, 0, 46.875, 5)
e.kind(46.625, 9, 'CHR')
e.line(46.625, 9, 46.875, 11)
e.kind(47.625, 0, 'CHR')
e.line(47.625, 0, 47.875, 4)
e.line(47.625, 9, 47.875)
e.line(59.75, 0, 60, 0)
e.line(59.75, 8, 60, 11)
save(e, 672, 28)
