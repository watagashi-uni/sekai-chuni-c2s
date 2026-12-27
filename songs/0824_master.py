"""Palette MASTER"""
from song import *
from draft import span
e = start()

# 7-10: the middle stays covered throughout the alternating flashes.
# Hold once, show every change of outline, and mark the subdivisions.
# Clear the partner tap by lifting only on the original upward trace.
for m in (7.25, 8.75, 10.25):
    start = e.t(m)
    e.cut(m, 7)
    e.clear(m, m+.26, ('FLK',))
    g = next(g for g in e.source.longs if g.tick == start and g.kind == 'GUIDE')
    pts = [(t, *span(x, w), (t-start)%24 == 0) for t, x, w, v in g.points]
    e.c.longs.append(Long('SLD', pts, air='AIR' if m == 8.75 else ''))
for m, x in ((7.5625, 8), (10.5625, 4), (59.4375, 12)):
    # 7, 10 and 59: the next tap falls 83 ms past the moving edge.
    e.kind(m, x, 'CHR')

# 15, 51 and 72: the two hands can alternate the wide lifts.
for m, x, air in ((15.5, 7, 'AIR'), (15.625, 4, 'AIR'),
                  (51.75, 5, 'AUR'), (72.75, 1, 'AUR')):
    e.note(m, x).air = air

# 18: let the left strip take the left part of the wide gold hit.
# The right hand lifts. Through 27, eight traces four ticks beyond
# a release are just outside its edge, reached by a quick swipe.
n = e.note(18, 8)
n.cell, n.width = 5, 11
e.long(18, 1).ex = True
for i, (x, way) in enumerate(((3, 'R'), (4, 'L'), (13, 'R'), (7, 'L'),
                               (11, 'L'), (9, 'R'), (0, 'L'), (7, 'R'))):
    n = e.note(18.375 + i*1.25 + 4/384, x)
    n.kind, n.flick = 'FLK', way

# 56 and 75: the taps are the actual heads of the flashing and
# narrowing strips. No second attack during the scroll jumps.
e.cut(56.5, 7)
e.cut(75.25, 7)
e.long(75.25, 7).ex = True

# 66: keep the continuous centre relay; aim the other hand's real
# tap at the left side of the gold panel while the first turns.
e.note(66.75, 6).width = 4

# 41, 63 and 65: the two hands exchange adjacent four- and
# five-key panels. Open a one-key gap between the true attacks.
for m, key, x, w in ((41.5, 4, 3, 4), (63.625, 5, 4, 3), (65.125, 9, 9, 3)):
    l = e.long(m, key)
    _, a, b, _ = l.points[0]
    l.points[:1] = [(l.tick, x, w, True), (l.tick+2, a, b, False)]
# 54: guard the head next to the narrowing arm. At 62 the
# free hand strikes the right side of the full-width key,
# clear of the incoming central tip.
e.long(54.25, 10).ex = True
n = e.note(62.75, 13)
n.cell, n.width = 11, 5

# 12 and 14: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12.5, 0, 0), (14, 11, 12)):
    e.line(m, x, m+0.25, y)
# 20-27 and 50: sustain the releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20, 11, 8), (22.5, 0, 4), (25, 3, 5), (27.5, 13, 9), (50.875, 11, 11)):
    e.line(m, x, m+0.25, y)
# 28 and 66: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m, x, y in ((28, 9, 11), (66, 11, 11)):
    e.line(m, x, m+0.25, y)
# 40: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(40.75, 0, 41.125, 0)
# 42: carry both flicks to the left in parallel across the rest.
e.line(42.5, 0, 42.75, 0)
e.line(42.5, 8, 42.75, 7)
# 53 and 54: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((53.25, 12), (54.5, 3)):
    e.line(m, x, m+0.25, x)
# 63: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(63.25, 0, 63.625, 4)
# 64 and 66: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((64.75, 11, 9), (66.25, 0, 0)):
    e.line(m, x, m+0.375, y)
save(e, 824, 30)
