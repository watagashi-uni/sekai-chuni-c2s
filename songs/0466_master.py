"""ガーネットの涙 MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 16: the middle is flicked up twice, an eighth apart, by one hand and
# then the other: each has an outside key for its other beat.
e.air(16, 5)

# 17, 17.375 and 19: a tap runs over one or two traces, 36-80 ms in all,
# into a hold whose head is a trace too. The finger never leaves: one
# strip with a step where it stops. At 19 both hands go out, rest, come
# back in, rest and go out again; only the left one stays to the lift.
for m, x, y in ((17, 7, 12), (17.375, 5, 0)):
    e.cut(m, x)
    arm = e.long(m+1/24, y)
    end = arm.last/384
    e.c.longs.remove(arm)
    e.slide((m, x, 4), (m+1/24, y, 4), (end, y, 4))
assert e.clear(17.01, 17.03, ('FLK',)) + e.clear(17.39, 17.4, ('FLK',)) == 2
for x, y in ((4, 0), (8, 12)):
    e.cut(19, x)
    e.drop(19+3/64, y)
    e.drop(19+19/64, x)
e.drop(19+27/64, 0)
e.clear(19.01, 19.43, ('FLK',))
steps = [(19, 0), (19+3/64, 1), (19.25, 1), (19+19/64, 0), (19.375, 0), (19+27/64, 1)]
e.slide(*[(m, (4, 0)[out], 4) for m, out in steps], (19.75, 0, 4), air='AIR')
e.slide(*[(m, (8, 12)[out], 4) for m, out in steps])

# 22: the free hand walks right along the guide, a trace every 0.11 s,
# and catches the other strip at the far edge. The same stroke goes left
# at 45.5; there it ends in the first of the side flicks. Both keep one
# width, with steps where the straight line meets whole cells.
e.clear(21.99, 22.45, ('FLK',))
e.drop(45.5, 11)
walk = ((0, 0), (2, 3), (3, 4), (5, 7), (6, 8), (8, 11))
e.slide(*[(22+i/16, x, 5) for i, x in walk], ex=True)
e.slide(*[(45.5+i/16, 11-x, 5) for i, x in walk], ex=True, air='AUL')

# 36: the held strip widens a step at a time under the right hand's keys.
# The last four are all flicked up, 0.22 s apart; that hand is free.
for m, x in ((36.5, 5), (36.625, 4), (36.75, 3), (36.875, 1)):
    e.air(m, x)

# 54-59: each phrase has a stroke of four traces and one of three along a
# guide, towards a tap of the other hand. The draft made strips of the
# first kind only; the second goes the same way, a step on every trace.
for m, xs in ((54.375, (12, 8, 4)), (55.375, (0, 4, 8)), (56.375, (12, 8, 4)), (57.375, (0, 4, 8)), (58.375, (0, 4, 8)), (59.375, (12, 8, 4))):
    assert e.clear(m, m+.13, ('FLK',)) == 3
    e.slide(*[(m+i/16, x, 4) for i, x in enumerate(xs)], ex=True)

# 11, 32.25, 33.125 and 35.375: both hands are flicked up with an empty
# beat after them, and land on the next pair. 34: the wide key ends the
# phrase and the next pair is a whole bar away.
for m, m2, pairs in ((11, 11.25, ((0, 4), (11, 8))), (32.25, 32.5, ((0, 0), (12, 12))),
                     (33.125, 33.375, ((4, 5), (8, 12))), (35.375, 35.625, ((0, 3), (11, 9)))):
    for x, y in pairs:
        e.line(m, x, m2, y)
        # Land on the key's own cells.
        t, _, _, h, action = e.c.lines[-1].points[-1]
        e.c.lines[-1].points[-1] = (t, *e.any(m2, y)[1:3], h, action)
e.line(34, 0, 35)

# 12, 13 and 14: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((12, 0, 0), (13, 0, 4), (14, 12, 8)):
    e.line(m, x, m+0.25, y)
# 19: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(19.75, 0, 19.9375, 3)
# 35: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(35, 0, 35.1875)
e.line(35, 11, 35.1875, 8)
save(e, 466, 28)
