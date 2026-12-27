"""おちゃめ機能 MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.lines.clear()

# 12-13 and 74-75: alternating floor gestures. The hand
# reverses twice, then leaves the centre in one straight line.
for a in (12, 74):
    for b, x, y, z in ((.125, 5, 3, 0), (.625, 8, 11, 13),
                       (.875, 5, 3, 0), (1.125, 8, 11, 13)):
        m = a+b
        e.cut(m, x)
        e.cut(m+3/16, z)
        e.slide((m, x, 3), (m+1/16, y, 3), (m+2/16, x, 3), (m+3/16, z, 3))

# 15, 23, 30 and 31: the next arm belongs to the other hand.
# Leave one panel between the outgoing tip and the fresh strike.
for m, x, y, w in ((15.25, 8, 9, 3), (23.25, 4, 4, 3),
                    (30.25, 8, 9, 2), (30.5, 8, 9, 2),
                    (31.125, 5, 5, 2), (31.375, 5, 5, 2)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (arm.last, y, w, True)

# 17 and 25: two parallel strokes. One hand returns into
# another trace-headed curve, the other flicks off its tip.
for m, a, b, c, d, way in ((17.5, 5, 0, 12, 7, 'L'), (25.5, 7, 12, 0, 5, 'R')):
    e.clear(m, m+.25)
    for x, y in ((a, b), (c, d)):
        arm = e.long(m+1/32, y)
        arm.ex = True
        arm.points.insert(0, (e.t(m), x, 4, True))
    e.cut(m+17/64, 3 if a == 5 else 9)
    arm = e.long(m, a)
    tail = e.long(m+9/32, b)
    arm.points.extend(tail.points)
    arm.air = tail.air
    e.c.longs.remove(tail)
    for i, x in ((17, 9 if a == 5 else 3), (18, d)):
        e.note(m+i/64, x).flick = way

# 21: both hands stay down. The quick side flicks point
# into silent or trace-headed holds, then into the crossing.
# Use the side changes as turns and lift only at the two ends.
e.clear(21, 21.75)
for m, x, rest in ((21, 5, ((21.15625, 0), (21.53125, 5))),
                   (20.5, 7, ((21.28125, 7), (21.40625, 12), (21.65625, 7)))):
    arm = e.long(m, x)
    arm.kind = 'SLD'
    for t, y in rest:
        tail = e.long(t, y)
        arm.points.extend(tail.points)
        arm.air = tail.air
        e.c.longs.remove(tail)

# 28: follow the two bowed returns with visible turns.
for m, x, y, air in ((28, 0, 5, 'AUL'), (28.5, 13, 8, '')):
    e.cut(m, x)
    e.cut(m+.25, y)
    e.cut(m+.5, x)
    g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(m))
    pts = []
    for t, a, w, _ in path(g):
        if t >= e.t(m+.49):
            continue
        f = abs((t-g.tick)/96-1)
        pts.append((t, round(x+(y-x)*(1-f*f), 3), 3, t in (g.tick, g.tick+96)))
    pts.append((e.t(m+.5), x, 3, True))
    e.c.longs.append(Long('SLD', pts, air=air))
e.air(33.5, 5)

# 45-46: follow the loop on the left after the two releases.
# The opposite lift stays independent. The stationary hold
# at 46.75 starts on the real tap, with no extra gold head.
e.clear(45.625, 46.126, ('FLK',))
arm = e.long(45.375, 12)
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == arm.last)
for t, x, w, _ in path(g)[1:]:
    if t >= e.t(46.109375):
        break
    show = t in (e.t(45.75), e.t(46))
    arm.points.append((t, round(x) if show else x, 4, show))
arm.points.append((e.t(46.125), 5, 4, True))
e.cut(46.75, 0)
e.drop(46.8125, 0)
e.hold(46.75, 46.875, 0, 4)

# 47-48: slow inward steps meet a tap on the opposite edge.
# The last two fast diagonals have separate guides and overlap
# on the beat. Preserve both paths without a central flick.
for m, x, y, z in ((47, 12, 10, 7), (48, 0, 2, 5)):
    e.cut(m, x)
    e.clear(m, m+.13, ('FLK',))
    e.slide((m, x, 4), (m+.05, y, 4), (m+.125, z, 4))
e.drop(48.75, 13)
e.cut(48.875, 8)
e.slide((48.75, 13, 3), (48.8125, 11, 3), (48.875, 9, 2), ex=True)
e.slide((48.875, 5, 3), (48.925, 3, 3), (49, 0, 3), ex=True)

# 55: move from the double taps into short headless holds.
# Keep all four real rests, lifting between the pairs.
e.clear(55, 56)
for m in (55, 55.25, 55.5, 55.75):
    for x, y in ((5, 0), (12, 7)):
        if m in (55.25, 55.75):
            x, y = y, x
        arm = e.long(m+1/32, y)
        arm.kind = 'SLD'
        arm.points.insert(0, (e.t(m), x, 4, True))

# 65-66: continue the tip across the guide and into the
# original return. Hold the centre through the last flashing
# guide and draw its jitter above the stationary pulses.
e.cut(65.6875, 9)
e.c.crushes.clear()
arm = e.long(65.375, 0)
tail = e.long(65.75, 7)
arm.points.extend(tail.points)
e.c.longs.remove(tail)
e.drop(66.8125, 7)
arm = e.long(66.5, 5)
arm.points.extend([(e.t(66.8125), 7, 2, True), (e.t(66.875), 7, 2, True)])
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(66.75):
        e.c.crushes.extend(trail(g))

# 72 and 75: sustain the left up into its pickup. The final
# two side strikes can alternate hands across the full width.
e.line(72.5, 0, 72.875, 0)
e.air(75.625, 0, 'AUL')

# 14: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(14, 0, 14.25, 0)
# 22 and 28: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((22, 12, 12), (22.5, 0, 0), (28, 11, 8)):
    e.line(m, x, m+0.25, y)
# 53: carry the right-hand flicks to the next taps while the left hand
# takes the offbeats.
for m in (53, 53.375):
    e.line(m, 11, m+0.1875, 8)
# 62, 63 and 64: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((62.25, 0), (63.25, 11), (64.25, 0)):
    e.line(m, x, m+0.25, x)
# 74: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(74, 12, 74.375, 8)
save(e, 480, 29)
