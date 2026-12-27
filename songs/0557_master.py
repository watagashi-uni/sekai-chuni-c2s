"""花溺れ MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.lines.clear()
e.c.crushes.clear()
# 0-2: draw the short quiet trails. Keep both hands down
# during the two stationary pulse trains until the joint up.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick < e.t(1.375):
        e.c.crushes.extend(trail(g))
e.clear(1.375, 2.01)
e.hold(1.375, 2, 1, 3, air='AIR')
e.hold(1.5, 2, 12, 3, air='AIR')
e.air(7.875, 4)

# 8: the two tips converge and immediately fan into narrow
# floor guides. Keep both hands down through the 29 ms exit
# instead of lifting one and restarting it inside the fork.
e.clear(8.5, 9.38)
for x, nodes in ((0, ((8.53125, 0, 4), (8.75, 0, 3), (8.875, 4, 3),
                       (9, 4, 3), (9.25, 4, 3), (9.375, 0, 3))),
                 (12, ((8.53125, 12, 4), (8.75, 13, 3), (9, 13, 3),
                        (9.125, 9, 3), (9.25, 9, 3), (9.375, 13, 3)))):
    arm = e.long(8.25, x)
    arm.air = ''
    arm.points.extend((e.t(t), y, w, True) for t, y, w in nodes)

# 10: hold both sides through the scroll jumps and the
# silent holds. Preserve the opening widths and three pulses.
e.clear(10.4375, 10.76)
for x, y in ((0, 0), (13, 8)):
    e.drop(10.5625, y)
    e.slide((10.4375, x, 3), (10.5625, y, 8), (10.625, y, 8),
            (10.75, y, 8), ex=True)

# 14-17: one slow sweep, then a separate stationary hold
# for each of the seven edge strikes. Lift on the traces.
e.cut(14, 12)
e.cut(14.5, 1)
e.slide((14, 12, 3), (14+2/11, 8, 3), (14+4/11, 4, 3), (14.5, 1, 3))
e.clear(14.5, 18, ('FLK',))
for m, x in ((14.5, 12), (15, 12), (15.5, 1), (16, 1),
             (16.5, 12), (17, 12), (17.5, 1)):
    e.cut(m, x)
    e.hold(m, m+.25, x, 3, air='AIR')

# 26-27: press the two halves of the shared head and take
# the later branches on the side they move towards.
for arm in e.c.longs:
    if arm.tick in (e.t(26.4375), e.t(27), e.t(27.5), e.t(27.75)):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True),
                          (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 40 and 60: both hands continue as at 8, now crossing.
# Keep the longer stationary sections and the mirrored turns.
for m, near, far, turn in ((40, 0, 11, 5), (60, 11, 0, 7)):
    e.clear(m+.5, m+1.25)
    e.cut(m+1.25, near)
    a = e.long(m+.25, 0 if near == 0 else 12)
    b = e.long(m+.25, 12 if near == 0 else 0)
    a.air = b.air = ''
    a.points.append((e.t(m+.53125), near, 5, True))
    if m == 40:
        g = next(g for g in e.source.longs if g.tick == e.t(m+.53125))
        # Blend the fractional endpoint into the integer relay.
        bend = e.t(m+.75)
        curve = path(g)
        _, u, v, _ = next(p for p in curve if p[0] == bend)
        for t, x, w, _ in curve:
            if g.tick < t < bend:
                f = (t-g.tick)/(bend-g.tick)
                a.points.append((t, round(x+(turn-u)*f, 3), round(w+(4-v)*f, 3), False))
    a.points.extend([(e.t(m+.75), turn, 4, True), (e.t(m+.875), near, 5, True),
                     (e.t(m+1.125), far, 5, True)])
    b.points.extend([(e.t(m+.53125), far, 5, True), (e.t(m+.75), far, 5, True),
                     (e.t(m+1.25), near, 5, True)])

# 47: separate the other hand's diagonal. The later 117 ms
# row has plenty of space for one uninterrupted fast swipe.
arm = e.long(47.25, 0)
arm.points[-1] = (arm.last, 4, 3, True)
e.air(48.25, 0, 'AUR')
e.swipe(48.5, 0, 'R')

# 54-56: restore the two repeated ups. The mirrored arc is
# a delayed unjudged echo of the one actual strike.
e.air(54.5, 9, 'AUR')
e.air(55, 0, 'AUL')
echo = next(g for g in e.source.longs if g.tick == e.t(56.5)+1)
e.c.longs.remove(next(l for l in e.c.longs if l.tick == echo.tick))
e.c.crushes.extend(trail(echo))

# 2: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(2, 1, 2.25, 4)
e.line(2, 12, 2.25)
# 3: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(3.75, 0, 4, 0)
# 7, 38 and 39: alternate the flicks over the rests, starting on the
# centre.
for m, x, y in ((7.625, 4, 7), (38.5, 8, 8), (38.75, 4, 3), (39, 0, 3), (39.25, 4, 8)):
    e.line(m, x, m+0.125, y)
# 14 and 15: carry the right-hand hold releases to the next hits while
# the left hand takes the offbeats.
for m, x, y in ((14.75, 12, 12), (15.25, 12, 9)):
    e.line(m, x, m+0.25, y)
# 17: keep the right hand up from the hold release to the next slide
# while the left takes the intervening tap.
e.line(17.25, 12, 17.4375, 12)
# 18: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(18.75, 0, 19, 3)
# 41: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((41.5, 11), (41.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 557, 29)
