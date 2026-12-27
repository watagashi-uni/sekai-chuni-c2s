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

# 14: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(14.25, 0, 14.375, 0)
# 14: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(14.75, 11, 14+5/6, 11)
# 18: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(18, 0, 18+1/12)
e.line(18, 9, 18+1/12, 12)
# 21: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(21, 0, 21+1/12, 3)
# 24: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(24.125, 0, 12, 24.25, 1)
e.land_pair(24.625, 3, 9, 24.75, 1)

# 1 and 3: the two groups move in from opposite sides, each ending at
# the centre before the next pair.
e.flicks(1, 1/64, 'RRR')
e.flicks(3, 1/64, 'LLL')
save(e, 662, 27)
