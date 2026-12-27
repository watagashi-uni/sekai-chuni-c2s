"""ロケットサイダー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m0-1: each ordinary tap follows a short zigzag on the
# ground. Keep all five traces and both straight sections.
e.c.lines.clear()
for g in source.longs:
    if g.tick >= e.t(1):
        break
    e.cut(g.tick/384, round(g.points[0][1]))
    e.cut(g.last/384, round(g.points[-1][1]))
    pts = {t: (*span(x, w), shown) for t, x, w, shown in g.points}
    for n in source.notes:
        if n.trace and g.tick < n.tick <= g.last:
            pts[n.tick] = (*span(n.cell, n.width), True)
    e.slide(*[(t/384, *pts[t]) for t in sorted(pts)])

# m6 and 26: the outward flick runs straight into the hold
# in 19 ms. Protect the heads, keeping both short holds.
for m in (6, 26):
    e.long(m+2/64, 13).ex = True
    e.long(m+26/64, 1).ex = True

# m22-23: keep the tiny steps where the three strips join,
# and the centre taps played over those turns.
l = e.long(22, 6)
for m, x in ((22.5, 5), (23, 7)):
    i = next(i for i, p in enumerate(l.points) if p[0] == e.t(m))
    l.points.insert(i, (e.t(m)-1, x, 4, False))

# m34: a gold trace starts the middle strip. m36-39: each
# central tap brushes a second gold trace only six ticks
# later. Swipe out from the tap rather than re-striking it.
e.long(34.25, 6).ex = True
for n in source.notes:
    if e.t(36) < n.tick < e.t(39.5) and n.trace:
        a = e.note(n.tick/384, span(n.cell, n.width)[0])
        a.kind, a.flick = 'FLK', 'L' if a.cell < 8 else 'R'

# m56 and 57: the hand opposite the held slide swipes out.
# Include the first trace as well as the one at the edge.
e.add('FLK', 56+33/64, 3, 4, flick='L')
e.add('FLK', 57+33/64, 9, 4, flick='R')

# m100-102: the three critical traces travel inwards, from
# a tap to the centre hold in 38 ms. Play through that sweep
# to the original stationary section, keeping the other tap.
for m, x in ((100.5, 13), (101.25, 2), (102, 13), (102.375, 2)):
    tap = e.note(m, x)
    e.cut(m, x)
    e.clear(m, m+1/32, ('FLK',))
    l = e.long(m+1/32, 7)
    l.kind, l.ex = 'SLD', tap.kind == 'CHR'
    l.points[:0] = [(tap.tick, tap.cell, tap.width, True)] + [
        (n.tick, *span(n.cell, n.width), False) for n in source.notes
        if n.trace and tap.tick < n.tick < tap.tick+12]

# 4: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(4, 8, 4.25, 8)
# 40 and 41: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((40.25, 0, 4), (40.75, 11, 11), (41.25, 0, 4), (41.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 48 and 49: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((48.25, 11, 8), (48.75, 0, 0), (49.25, 11, 8), (49.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 64-68 and 100-101: alternate the slide releases, starting on the
# left. Leave the long notes to the opposite hand.
for m, x in ((64, 0), (68, 11), (100.5, 0), (101.25, 11)):
    e.line(m, x, m+0.25, x)
# 80: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(80.25, 0, 80.5, 3)
# 88: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(88.25, 8, 88.5, 9)
save(e, 665, 31)
