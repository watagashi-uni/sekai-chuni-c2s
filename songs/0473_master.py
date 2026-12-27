"""マインドブランド MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 12.5, 14.5 and 16: one hand comes back to the middle as the other one
# strikes beside it and goes out the other way. Hold the inner edge of
# the first strip a cell short of the new head.
for m, key, half, edge in ((12.25, 13, 12.375, 9), (14.25, 0, 14.375, 7), (14.5, 8, 15.875, 9)):
    arm = e.long(m, key)
    for i, (t, a, w, show) in enumerate(arm.points):
        if t <= e.t(half): continue
        lo, hi = (max(a, edge), a+w) if edge == 9 else (a, min(a+w, edge))
        arm.points[i] = (t, round(lo, 2), round(hi-lo, 2), show)

# 13.5, 15.5 and 17.5: after two short holds the hand turns back over two
# traces 24 ms apart. One swipe, with the guide. 19: the same turn off
# a tap, a trace that sticks out on the far side.
for m, x, y, way in ((13.5, 8, 11, 'R'), (15.5, 5, 3, 'L'), (17.5, 13, 11, 'L')):
    e.note(m, x).flick = way
    n = e.note(m+1/64, y)
    n.kind, n.flick = 'FLK', way
for m, x, way in ((19, 12, 'R'), (19.25, 1, 'L'), (19.5, 12, 'R'), (19.75, 1, 'L')):
    n = e.note(m+1/64, x)
    n.kind, n.flick = 'FLK', way

# 18: both hands are flicked outwards into guides that close on the two
# edges, with nothing after them. Real lifts: follow them in the air
# instead of drawing their outlines.
assert all(z.tick == e.t(18) for z in e.c.crushes)
e.c.crushes = []
for x, edge in ((0, 0), (8, 14)):
    e.line(18, x, 18.25)
    e.c.lines[-1].points[-1] = (e.t(18.25), edge, 2, 5., True)

# 28.5: the right hand follows one guide from its tap, a turn on every
# beat, while the left one plays wider and wider keys. One strip with a
# step on every trace, up to the last one; the rest of the guide only
# goes behind the other hand's strip.
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(28.5))
nodes = ((28.5, 12, 4), (28.75, 8, 4), (29, 12, 4), (29.25, 8, 4), (29.5, 12, 4), (29.75, 5, 3), (30, 9, 3))
for m, x, w in nodes: e.cut(m, 6 if m == 29.75 else x)
points = [(28.5, 12, 4)]
for (a, x, w), (b, y, v) in zip(nodes, nodes[1:]):
    start_, end_ = g.at(e.t(a))[0], g.at(e.t(b))[0]
    for i in range(1, 8):
        m = a+(b-a)*i/8
        f = (g.at(e.t(m))[0]-start_)/(end_-start_)
        points.append((m, round(x+(y-x)*f, 2), round(w+(v-w)*f, 2), False))
    points.append((b, y, v))
e.slide(*points, ex=True)

# 75 and 77: the free hand taps its half and stays there on a guide. A
# quarter on, the other hand's strip jumps over under it. Hold up to the
# jump, or the strip arrives where nobody is.
for m, x in ((75, 8), (77, 0)):
    e.cut(m, x)
    e.hold(m, m+.25, x, 8)

# 78.25: the last hold begins with a trace on the strip that has just
# opened to the full field. Nobody lets go: a step, not a second press.
arm, end = e.long(78, 8), e.long(78.25, 0)
arm.points.append(end.points[-1])
e.c.longs.remove(end)

# 78.41: the scroll stands still over the last hold and two crosses
# flash on it, four strokes with neither head nor end. Drawn in black.
for l in e.source.longs:
    if l.kind != 'GUIDE' and not l.head and not l.end and l.tick == 30110:
        e.draw(*((q[0]/384, q[1]+q[2]/2) for q in l.points), color='BLK')

# 3: the full key ends the opening, with an empty bar after it. 26.25 and
# 47.5: both hands are flicked up before the next pair. 48.5: the left
# hand stays up while the other one sweeps the whole field under it.
e.line(3, 0, 4)
for m, x, m2, y in ((26.25, 0, 26.5, 0), (26.25, 8, 26.5, 11), (47.5, 0, 48.5, 0), (47.5, 11, 48.5, 8), (48.5, 0, 49.25, 4)):
    e.line(m, x, m2, y)
    # A flick over half the field closes onto the narrow key.
    t, _, _, h, action = e.c.lines[-1].points[-1]
    e.c.lines[-1].points[-1] = (t, *e.any(m2, y)[1:3], h, action)

# 5-9 and 33-36: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((5.5, 0, 4), (9.5, 11, 8), (33.25, 11, 11), (34.25, 11, 12), (36.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 34: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(34.75, 0, 35, 0)
# 35 and 76: carry the right-hand releases to the next hits while the
# left hand takes the long notes.
for m, x in ((35.25, 11), (76, 8), (76.5, 8)):
    e.line(m, x, m+0.25, x)
# 38: hold both slide releases up to the next chord.
e.line(38.75, 0, 39, 3)
e.line(38.75, 8, 39, 8)
# 63: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(63, 0, 63.5, 0)
# 66: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(66, 0, 66+1/6, 5)
# 74: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(74.5, 0, 74.75, 0)
save(e, 473, 28)
