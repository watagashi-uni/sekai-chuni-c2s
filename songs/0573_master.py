"""はじまりの未来 MASTER"""
from song import *
e = start()
from draft import path
e.ground()
e.flow()

# 17-24, 59-63: strips that start on a trace. The hand only has
# to be there: gold heads.
for g in e.source.longs:
    if g.kind != 'GUIDE' and g.head and g.trace_head:
        for l in e.c.longs:
            if l.tick == g.tick and abs(l.points[0][1]-g.points[0][1]) < 1.5: l.ex = True

# 19: one gold trace covers the tail of one strip and the
# head of the next: gold too.
e.long(19, 8).ex = True

# 24: the guide leads on from the end of the left strip, back
# to the edge and then right across, a trace every 64 ms. The
# same hand stays down and shows a step on each of them.
e.clear(24.1, 24.47, ('FLK', 'TAP'))
arm = e.long(23.5, 8)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(24):
        arm.points += [(t, x, w, False) for t, x, w, _ in path(g)[1:] if t < e.t(24.125)-2]
arm.points += [(e.t(24+(48+16*i)/384), x, w, True) for i, (x, w) in enumerate(
    ((1, 3), (3, 2), (4, 3), (5, 3), (7, 2), (8, 3), (9, 3), (11, 2), (12, 3)))]

# 29 and 30: 23 ms after both strips end, a trace on the inside
# of each. A swipe out of the tail, over the keys beyond it.
for m, x, y, w, way in ((29, 3, 3, 2, 'L'), (29, 10, 9, 3, 'L'), (30, 5, 4, 3, 'R'), (30, 12, 11, 2, 'R')):
    n = e.note(m+1/64, x)
    n.kind, n.flick, n.cell, n.width = 'FLK', way, y, w

# 36: the gold traces go outwards like the plain ones opposite.
for m, x in ((36.25+1/64, 2), (36.375+1/64, 1)):
    n = e.note(m, x)
    n.kind, n.flick = 'FLK', 'L'

# 38: four boxes, each a key with a still guide of an eighth on
# it. Held as long as they are drawn, hand after hand. The
# last one is a touch and a lift.
for m, x, w in ((38.125, 11, 5), (38.25, 0, 5), (38.375, 8, 4), (38.5, 4, 4)):
    e.cut(m, x)
    e.hold(m, m+.125, x, w)
e.kind(38.625, 9, 'CHR')
e.air(38.625, 9)

# 40: the shaking dies away in two ragged guides. One line each
# down their middle, in one piece.
e.c.crushes = [z for z in e.c.crushes if not e.t(40.1) <= z.tick < e.t(40.4)]
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(40.125):
        e.draw(*((p[0]/384, p[1]+p[2]/2) for p in g.points), color='YEL')

# 51-52: four quavers on the broad strip: head, stem and flag.
e.c.crushes = [z for z in e.c.crushes if not e.t(51.9) <= z.tick < e.t(52.36)]
for m, x in ((51, 9.33), (52, 8), (52.125, 6.67), (52.25, 9.33)):
    a = m*384+(347 if m == 51 else 11)
    for t in (1, 5): e.draw(((a+t)/384, x+.1), ((a+t)/384, x+2), color='BLK')
    e.draw((a/384, x+2), ((a+28)/384, x+2), ((a+19)/384, x+4.9), color='BLK')

# 58, 59, 61 and 62: tap, a trace or two, then a strip on a
# trace head, all inside 75 ms. One press that slides into the
# strip and stays down.
for m, k, x, w, y in ((58.875, 18, 7, 5, 12), (59.375, 12, 5, 6, 1), (61.375, 12, 5, 6, 12), (62.875, 12, 5, 6, 1)):
    e.cut(m, x+1)
    e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(m) < n.tick < e.t(m)+k)]
    arm = e.long(m+k/384, y)
    arm.kind, arm.ex = 'SLD', True
    arm.points.insert(0, (e.t(m), x, w, True))

# 59-64: the strip widens under the other hand's sweep, which
# takes it over on the last trace. The step is shown there.
for m, x in ((59.65625, 0), (61.65625, 5), (63.40625, 0), (64.40625, 5)):
    t, i = e.t(m), 0
    arm, i = next((l, i) for l in e.c.longs for i, p in enumerate(l.points) if p[0] == t+2 and p[1:3] == (x, 11))
    arm.points[i] = (t+2, x, 11, True)
    if arm.points[i-1][0] == t: arm.points[i-1] = (*arm.points[i-1][:3], False)

# 8, 39, 71 and 79: both sides end a phrase on an up. Up with
# both hands and down on the next pair, a quarter later.
for m, m2, x, y, u, v in ((8.75, 9, 0, 0, 12, 12), (39.375, 39.625, 0, 0, 14, 14),
                          (71.875, 72.125, 0, 0, 14, 14), (79.875, 80.1875, 0, 6, 12, 9)):
    if m > 71: e.kind(m, x, 'CHR')
    e.line(m, x, m2, y)
    e.line(m, u, m2 if m < 79 else 80.125, v)

# 9, 11 and 13: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9, 9, 9), (11, 0, 3), (13, 9, 9)):
    e.line(m, x, m+0.1875, y)
# 9-12 and 62-63: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((9.875, 4), (10.375, 8), (11.875, 8), (12.375, 4), (62.875, 11), (63.875, 0)):
    e.line(m, x, m+0.25, x)
# 41, 42 and 43: carry the paired slide releases over the gap to the
# two new heads.
for m, x, y in ((41.625, 1, 0), (41.625, 8, 5), (42.625, 1, 0), (42.625, 8, 11), (43.625, 1, 0),
                (43.625, 8, 5)):
    e.line(m, x, m+0.375, y)
# 67-70: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((67.25, 9, 8), (68.25, 9, 8), (69.25, 0, 4), (70.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 573, 28)
