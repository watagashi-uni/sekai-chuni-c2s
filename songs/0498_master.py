"""はしる! とおく! とどく! MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()

# 1-4: the hand can stay on one edge for the entire guide.
# Switch sides on the original strikes. Keep the inner taps.
e.clear(1, 3+1/384, ('FLK',))
for m, b, x in ((1, 3, 1), (3, 4, 12)):
    e.cut(m, x)
    e.hold(m, b, x, 3)
e.cut(4, 12)

# 10 and 12: put the trace head on the exposed side of
# the passing slide. Preserve both sets of shaking frames.
for m, x in ((10.125, 5), (12.125, 8)):
    arm = e.long(m, 5)
    arm.points[:1] = [(arm.tick, x, 3, True),
                      (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
# 19 and 21: independent adjacent hands, one panel apart.
for m, x, y in ((19.5, 0, 4), (21.5, 12, 9)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, 3, True)

# 28 and 67: a short flick leads into a trace-headed arc.
# Enter it from the actual strike and keep its curve.
for m, x, y, z in ((28.5, 7, 8, 9), (67, 5, 4, 3)):
    e.cut(m, x)
    e.cut(m+1/64, y)
    arm = e.long(m+1/32, z)
    arm.points.insert(0, (e.t(m), x, 4, True))
e.air(30, 5, 'AUL')
e.air(30.1875, 5, 'AUR')

# 31-35: the left ribbon narrows around a fixed hand until
# the opposite strike. The right hand then holds in place.
e.clear(31.375, 35.75, ('FLK',))
arm = e.long(31.375, 0, end=True)
arm.points.extend([(e.t(31.875), 1, 3, True), (e.t(32.625), 1, 3, True),
                   (e.t(33.5), 1, 3, True)])
e.cut(33.5, 12)
e.hold(33.5, 35.5, 12, 3)

# 35-38: the repeating turns stay on the floor, with the
# real up on the last beat. Straight edges between corners.
for m, x, y, z in ((35.875, 5, 1, 0), (37.875, 7, 11, 12)):
    e.cut(m, x)
    e.cut(m+1, x)
    e.slide((m, x, 4), (m+.125, y, 4), (m+.25, x, 4),
            (m+.375, y, 4), (m+.5, x, 4), (m+.75, z, 4),
            (m+1, x, 4), air='AIR')

# 39-41: trace both original curved crossings to their
# lifts. The four loose staircase pulses have no guide.
e.clear(39.75, 40.01)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(39.75):
        points = path(g)
        mid = next(i for i, p in enumerate(points) if p[0] == e.t(39.875))
        p = points[mid]
        points[mid] = (p[0], round(p[1]), 5, True)
        e.c.longs.append(Long('SLD', points, ex=True, air='AIR'))
for m, x in ((40.375, 1), (40.5, 4), (40.625, 7), (40.75, 9)):
    e.kind(m, x, 'CHR')
e.clear(40.875, 41.4)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(40.875), e.t(41.125)):
        arm = Long('SLD', path(g), ex=True)
        if g.tick == e.t(40.875):
            arm.points.append((e.t(41.375), 7, 2, True))
        else:
            arm.points.insert(0, (e.t(40.875), 12, 3, True))
        arm.air = 'AIR'
        e.c.longs.append(arm)

# 42-45: paired lifts fall back on the mirrored pickups.
e.kind(43.375, 7, 'CHR')
for m, x, y, b, u, v in ((42, 0, 5, 42.375, 9, 12),
                          (43.375, 1, 7, 43.75, 0, 5),
                          (44, 5, 11, 44.375, 1, 4),
                          (45.375, 7, 12, 46, 1, 9)):
    if b in (43.75, 46):
        for z in (u, v):
            e.long(b, z).ex = True
    e.line(m, x, b if b != 42.375 else 42.5, u)
    e.line(m, y, b if b != 44.375 else 44.5, v)

# 47: the last trace is still inside the converging tips.
# Keep the hand down through the end of the speed effect.
e.cut(47.25, 7)
arm = e.long(46, 1)
arm.points.append((e.t(47.25), 7, 2, True))
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(47)]

# 58 and 60: keep the real centre attacks on the side
# the new hand can reach, with the moving ribbon intact.
e.place(58.25, 4, 9, 3)
e.place(60.25, 4, 4, 3)

# 71 and 73: return to the same hold on a quick outside
# turn. At 75 and 77 the opposite hand enters a new hold
# while the first hand flicks away from the pickup.
for m, x, y in ((71, 0, 5), (73, 12, 7), (75, 0, 5), (77, 12, 7)):
    e.cut(m, x)
    e.clear(m, m+1/32, ('FLK',))
    arm = e.long(m+1/32, y)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), x, 4, True))
    if m < 75:
        e.clear(m+.21875, m+.28, ('FLK',))
        arm.points.append((e.t(m+.25), x, 4, True))
        tail = e.long(m+.28125, y)
        arm.points.extend(tail.points)
        arm.air = tail.air
        e.c.longs.remove(tail)
for m, x, y, z, w in ((75.25, 5, 8, 11, 5), (76.375, 0, 3, 5, 5),
                       (77.25, 5, 3, 0, 5)):
    e.cut(m, x)
    e.cut(m+1/64, y)
    arm = e.long(m+1/32, z)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), x, w, True))
# 75 and 77: leave a panel between the departing tip and
# the other hand's strike 41 ms later. The outer flicks
# then follow the tip without swallowing the middle attack.
for m, x, a, b in ((75, 0, 5, 9), (77, 12, 8, 5)):
    first = e.long(m, x)
    first.points[1:] = [(t, a, 3, show) for t, _, _, show in first.points[1:]]
    other = e.long(m+.25, 5)
    other.points[0] = (other.tick, b, 2, True)
    other.ex = True

e.kind(78.125, 8, 'CHR')
e.long(76.625, 5, end=True).air = 'AUL'
e.kind(78.1875, 5, 'CHR')

# 4: keep both hands up from the slide releases to the next pair of
# hits.
e.line(4.75, 1, 5, 0)
e.line(4.75, 11, 5, 7)
# 9 and 11: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((9, 0, 0), (9.25, 11, 12), (11, 11, 11), (11.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 13 and 15: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((13.5, 0), (15.5, 11)):
    e.line(m, x, m+0.375, x)
# 18: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((18, 11), (18.25, 0), (18.5, 11)):
    e.line(m, x, m+0.25, x)
save(e, 498, 29)
