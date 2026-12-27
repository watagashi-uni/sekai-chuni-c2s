"""ULTRA C MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 7, 43 and 47: the hand that strikes the edge runs back over two traces
# in 60 ms, first on one side and then on the other. No guide is drawn
# here, so turn the flicks the way they go by hand.
for m, xs, way in ((7, (8, 5), 'L'), (7.5, (3, 5), 'R'), (43, (5, 3), 'L'), (43.5, (3, 5), 'R'), (47, (3, 5), 'R'), (47.5, (5, 3), 'L')):
    for i, x in enumerate(xs, 1):
        e.note(m+i/64, x).flick = way

# 8, 44 and 48: two strips close in the middle, and two guides with a
# trace on each lead straight out to the next ones, whose heads are traces
# too. Nobody lifts: one strip a hand from the pair before the bar to the
# flick after it. In the middle they lie a cell apart, so that neither can
# be read as the other one.
for m, left, right, x in ((7.8125, 1, 9, 12), (43.8125, 0, 9, 11), (47.8125, 0, 9, 11)):
    m2 = m+7/32
    assert e.clear(m2-1/32, m2, ('FLK',)) == 2
    for head, mid, out in ((left, 5, 0), (right, 6, x)):
        arm, rest = e.long(m, head), e.long(m2, out)
        arm.points[-1] = (arm.last, mid, 5, True)
        arm.points += rest.points
        arm.air = rest.air
        e.c.longs.remove(rest)

# 25.1667: both stepped strips are flicked to the right at the end.
e.long(25+1/6, 0).air = 'AUR'

# 26 and 36.8125-38.5625: a tap, one trace 30 ms on and a strip or a hold
# with a trace for a head. The finger goes along and stays down.
for m, x, w, m2, y in ((26, 8, 5, 26+1/48, 5), (36.8125, 11, 5, 36+5/6, 5), (37, 0, 4, 37+1/32, 5), (37.5, 5, 4, 37+17/32, 0),
                       (38, 12, 4, 38+1/32, 7), (38.5, 7, 4, 38+17/32, 12), (38.5625, 0, 5, 38.5625+1/32, 5)):
    e.cut(m, x)
    e.clear(m, m2, ('FLK',))
    arm = e.long(m2, y)
    arm.kind, arm.ex = 'SLD', True
    arm.points.insert(0, (e.t(m), x, w, True))

# 39.5: one hand holds the middle. The other one crosses the field three
# times, quickly to the right along a guide and back along a strip, and
# stays at the right edge. One strip with a step at every turn; the hold
# goes back to PJSK's own shape.
e.drop(39.5, 5)
e.hold(39.5, 40, 5, 6, air='AIR')
e.cut(39.5, 0)
back, again, end = e.long(39+17/32, 12), e.long(39+23/32, 12), e.long(39+43/48, 12)
e.c.longs = [l for l in e.c.longs if l not in (back, again, end)]
e.c.longs.append(Long('SLD', [(e.t(39.5), 0, 4, True), *back.points, *again.points, (e.t(39+29/32), 12, 4, True), (e.t(40), 12, 4, True)], ex=True, air='AIR'))

# 8.75, 31.875, 40 and 44.25: both hands are flicked up and the next pair
# is a beat or more away, with nothing between.
for m, m2, pairs in ((8.75, 9, ((0, 0), (9, 11))), (31.875, 32.5, ((0, 0), (8, 11))), (40, 40.25, ((5, 0), (12, 7))), (44.25, 44.5, ((0, 0), (9, 11)))):
    for x, y in pairs:
        e.line(m, x, m2, y)
        # A flick over half the field closes onto the narrow key.
        t, _, _, h, action = e.c.lines[-1].points[-1]
        e.c.lines[-1].points[-1] = (t, *e.any(m2, y)[1:3], h, action)

# 8: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(8.25, 0, 8.5, 5)
e.line(8.25, 12, 8.5)
# 10: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(10.875, 11, 11, 11)
# 19, 33 and 35: bring each raised hand back on its next slide after
# the gap.
for m, x in ((19.875, 11), (33.5, 12), (35.5, 0)):
    e.line(m, x, m+0.125, x)
# 21: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(21.25, 12, 21.5, 12)
# 21: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(21.75, 12, 21.875, 12)
# 22: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(22.25, 0, 22.4375, 4)
save(e, 471, 28)
