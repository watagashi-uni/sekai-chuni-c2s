"""メインキャラクター MASTER"""
from song import *
from draft import trail
e = start()
# 1-3: the short strikes have guide tails but no sustained
# input. Draw the three stationary trails without extra heads.
for g in e.source.longs:
    if g.kind == 'GUIDE':
        e.c.crushes.extend(trail(g))

# 10-15: the long expanding wave stays down. Take the three
# actual centre hits on the side of the incoming tap hand.
# That way each is a new press even where the two centres meet.
for m, x, y, w in ((10.875, 5, 9, 2), (12.875, 4, 4, 3), (14.875, 3, 9, 4)):
    e.place(m, x, y, w)
# The passing ribbon can reach the following taps early.
e.kind(13, 4, 'CHR')
e.kind(15, 7, 'CHR')
e.line(16.5, 0, 17)

# 47: the right hand takes the silent shaking arm.
# The left half of the wide up returns to the left curve.
e.place(47.875, 0, 0, 8)
e.long(47.875, 11).ex = True
e.long(48.25, 0).ex = True
e.line(47.875, 0, 48.25, 0)
# 51: separate the first loop's release from the other hand.
arm = e.long(50.875, 7)
arm.points[-1] = (arm.last, 9, 3, True)

# 55-56: all six short outer flicks fit the original taps.
# 76-77: the raised hand lands on the edge and sweeps right.
# Continue the held arm out of the centre with a visible step
# and use the free side of that step for the new left branch.
e.line(76.5, 0, 76.875, 0)
e.note(77+1/64, 3).flick = 'R'
arm = e.long(76.5, 11)
turns = [l for l in e.c.longs if l.tick == arm.last]
for turn in turns:
    if turn.points[1][1] < 5:
        turn.points[:1] = [(turn.tick, 5, 2, True),
                           (turn.tick+2, *turn.at(turn.tick+2), False)]
        turn.ex = True
    else:
        arm.points[-1] = (arm.last, 9, 2, True)
        arm.points.extend(turn.points[1:])
        arm.air = turn.air
        e.c.longs.remove(turn)
save(e, 541, 29)
