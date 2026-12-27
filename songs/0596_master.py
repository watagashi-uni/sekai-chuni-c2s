"""D/N/A MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m8: these are four pairs of short gold holds. The critical
# traces are their exact releases, not another chord to hit.
for l in e.c.longs:
    if l.tick//384 == 8 and l.kind == 'HLD' and l.last-l.tick == 12:
        l.ex = True
        e.cut(l.last/384, l.points[-1][1])

# m9-12, 15-16 and 23-24: the strips pile up from one side.
# At m11.39 and 23.77 all four contain keys 0-4, so one hand
# covers the entire stack while the other sweeps to the right.
# Keep the widths and every separate head and release.

# m24.75: three leftward traces shrink the full-width release
# in 50 ms. Follow the contraction and lift at its actual tip.
e.cut(24.75 + 1/96, 1)
l = e.long(23, 1)
l.points.extend((n.tick, *span(n.cell, n.width), n.tick == e.t(24 + 25/32))
                for n in source.notes if e.t(24.75) < n.tick <= e.t(24 + 25/32))

# m27: preserve the two moving voices on top of both broad
# strips. Their outward releases coincide with unjudged ends
# on the same keys, so count one lift per side.
for l in e.c.longs:
    if l.tick == e.t(27) and l.points[0][2] == 4:
        l.ex = True

# m34/54: the gold tap is the start of the headless curve.
for m, x in ((34, 12), (54, 1)):
    e.cut(m, x)
    e.long(m, x).ex = True

# m37: the free hand lifts from the exposed side of each
# wide strip. The other hand stays down through the short hold.
for m, x in ((37, 10), (37.25, 5), (37.5, 7)):
    e.kind(m, x, 'CHR')
    e.air(m, x)

# m38-41 and 58-60: a trace juts out on the side of each tap
# four ticks later. Keep its direction, including the swipe
# at m59.75 while the opposite thumb takes over the held left.
for n in source.notes:
    if n.trace and not n.flick and (38 <= n.tick/384 < 42 or 58 < n.tick/384 < 61):
        x, w = span(n.cell, n.width)
        e.add('FLK', n.tick/384, x, w)
        e.note(n.tick/384, x).flick = 'R' if x >= 7 else 'L'

# m43 and 45: keep both steps of each paired outward swipe
# before the jump, including the middle traces four ticks in.
for m, pair in ((43.75, ((3, 5), (9, 4))), (45.75, ((3, 4), (8, 5)))):
    for x, w in pair:
        e.add('FLK', m + 1/96, x, w)
        e.note(m + 1/96, x).flick = 'R' if m == 43.75 else 'L'

# m51-53: a full-width plain trace coincides with each real
# gold hit (or follows by one tick). These are already taken by
# the hitting fingers. Remove only the six duplicate full holds,
# which would give adjacent gold hits shared keys.
e.c.longs = [l for l in e.c.longs if not (e.t(51) <= l.tick < e.t(54)
             and l.kind == 'HLD' and l.points[0][2] == 16)]

# m39: a left up release and two repeated ups while right plays.
# m57: the three nested holds lift in sequence. Left can cover
# the remaining strips with its thumb while tapping the edge.
# Keep the exact widths of the three rising traces.
e.clear(39.875, 40.01, ('FLK',))
e.line(39.75, 1, 40)
e.plates((39.875, 0, 5, 5), (40, 0, 5, 5))
e.clear(57.75, 58.01, ('FLK',))
e.c.lines.append(Line('HLD', [(e.t(57.75), 8, 8, 5, False),
                              (e.t(57.875), 7, 9, 5, False),
                              (e.t(58), 5, 11, 5, True)]))
e.plates((57.75, 8, 8, 5), (57.875, 7, 9, 5), (58, 5, 11, 5))

# m59: this time two left ups start on the hold, which runs
# all the way through. Right thumb holds at key 4 while its
# outer fingers tap. Keep the first plate clear of the tap at 3.
e.cut(59.75, 1)
e.cut(59.875, 1)
e.add('CHR', 59.75, 0, 3)
e.line(59.75, 1, 60)
e.long(59.5, 1).air = ''
e.plates((59.75, 0, 3, 5), (59.875, 0, 5, 5))

# m77: four full-width gold ups 100 ms apart, with no more
# ground hits. Lift from the first, pulsing on each of the
# three remaining strokes through the end.
e.clear(77.8125, 78)
e.line(77.75, 7, 77.9375)
e.plates(*[(77.75+i/16, 0, 16, 5) for i in (1, 2, 3)])

# 15 and 23: keep each separate head in the stack. The
# other hand moves out in two 25 ms steps at a time.
for m, x, way in ((15, 3, 'L'), (23, 11, 'R')):
    e.flick(m+17/64, 7, way)
    e.flick(m+34/64, x, way)

# 6, 29, 36 and 62: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((6, 12, 12), (29, 12, 12), (36.25, 0, 0), (62, 8, 11)):
    e.line(m, x, m+0.25, y)
# 8, 25 and 39: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((8.75, 12, 8), (25, 0, 3), (39.5, 11, 11)):
    e.line(m, x, m+0.25, y)
# 17 and 18: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((17.5, 12, 9), (18.5, 0, 3)):
    e.line(m, x, m+0.3125, y)
# 18 and 19: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((18, 0, 3), (19, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 26: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(26, 8, 26.25, 12)
# 42-45: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((42, 12, 9), (42.5, 11, 8), (43, 12, 8), (44, 0, 4), (44.5, 1, 5), (45, 0, 5)):
    e.line(m, x, m+0.1875, y)
save(e, 596, 31)
