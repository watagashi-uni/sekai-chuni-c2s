"""エンパープル MASTER"""
from song import *
e = start()
e.c.lines.clear()
e.c.crushes.clear()
# 15: the left hand follows the two quick traces inwards.
# The right hand lifts out of the way.
e.note(15.875+1/64, 3).flick = 'R'

# 20: one hand can cover the two adjacent flashing strips.
# Open the middle once, mark each pulse as a visible step
# and lift on the original full accent.
e.clear(20, 20.26)
e.slide((20, 8, 3), *((20+i/24, 5, 6) for i in range(1, 6)),
        (20.25, 3, 10), ex=True, air='AIR')
# 24: follow the widening critical stroke into the side up.
e.drop(23.875, 5)
e.slide((23.875, 5, 4), (23.9375, 8, 4), (24, 11, 5), ex=True, air='AUR')

# 25 and 52: these eight small position changes make one
# straight sweep. The earlier one continues out of a tip.
e.clear(25.5, 25.84, ('FLK',))
arm = e.long(25, 11)
arm.points.extend([(e.t(25.5+4/33), 4, 5, True),
                   (e.t(25.5+8/33), 8, 5, True),
                   (e.t(25.5+1/3), 11, 5, True)])
e.clear(52.5, 52.84)
e.slide((52.5, 0, 5), (52.5+4/33, 4, 5),
        (52.5+8/33, 8, 5), (52.5+1/3, 11, 5), ex=True)

# 27-32: one hand stays up beside the other hand's turn.
for m, x in ((27.75, 11), (28.75, 0), (31.75, 11), (32.75, 0)):
    e.line(m, x, m+.25, x)
e.line(30.5, 11, 30.75, 8)

# 34 and 60: start the fan on opposite sides of the common
# head. Keep both halves of the widening and the releases.
for arm in e.c.longs:
    if arm.tick == e.t(34.6875):
        x, w = (4 if arm.points[-1][1] == 0 else 8), 4
    elif arm.tick == e.t(60.6875):
        x, w = (5 if arm.at(e.t(60.875))[0] == 0 else 8), 3
    else:
        continue
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 41-46: the free hand takes the short inward strokes
# while several original ribbons move together. Strike the
# exposed side of the wide accent at their common centre.
for m, x, y in ((41.875, 3, 0), (43.875, 7, 11), (45.875, 3, 0)):
    e.clear(m, m+.13)
    e.slide((m, 5, 5), (m+.125*(x-5)/(y-5), x, 5), (m+.125, y, 5))
e.place(46.25, 0, 12, 4)

# 5 and 36: carry the left-hand flicks to the next taps while the right
# hand takes the offbeats.
for m, x, y in ((5, 0, 3), (36.25, 1, 5)):
    e.line(m, x, m+0.1875, y)
# 8 and 10: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((8.5625, 8), (10.5625, 4)):
    e.line(m, x, m+0.25, x)
# 24: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(24, 11, 24.25, 11)
# 30 and 56: alternate the slide releases over the rests, starting on
# the left.
for m, x, y in ((30.75, 0, 0), (56.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 33 and 59: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((33.6875, 0, None), (33.6875, 8, 8), (59.6875, 0, 5), (59.6875, 8, None)):
    e.line(m, x, m+0.1875, y)
# 36: carry the right flick outwards to the next tap.
e.line(36, 9, 36.25, 12)
save(e, 507, 29)
