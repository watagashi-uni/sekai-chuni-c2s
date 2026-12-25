"""告白 MASTER"""
from song import *
e = start()

# m13: carry the lifts across the gap to the next keys.
e.line(13, 0, 13.125, 3)
e.kind(17.5, 8, 'CHR')
e.line(17.5, 8, 17.625, 7)
e.kind(18.5, 0, 'CHR')
e.line(18.5, 0, 18.625, 4)
e.line(20, 8, 20.125, 5)

# m36: only the first arm has a real head. The fourth is
# offset by one tick. Let one centre strike feed all four.
e.long(36 + 1/384, 7, slack=0).points[0] = (e.t(36), 7, 2, True)
for arm in e.c.longs:
    if arm.tick == e.t(36):
        arm.ex = True

# m2.03125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(2.03125, 7).ex = True
save(e, 662, 27)
