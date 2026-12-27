"""アブノーマリティ･ダンシンガール MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m6.75 and 7. The narrow hit on the right and the full hold
# really do sit on the undulating slide. Leave that slide wide.

# m35.875, 41.875, 48.5 and 86.5. The centre gold hit starts
# a headless hold or a fan. Divide it between the two branches.
for m in (35.875, 41.875, 48.5, 86.5):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True
            if m != 35.875:
                l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)

# m46 and 84. One hand takes the entire S curve, the other
# sweeps five traces left in 34 ms. Keep the two paths distinct
# through their crossing. The second S ends on a wider guide.
for m in (46, 84):
    e.c.longs = [l for l in e.c.longs if not e.t(m) <= l.tick < e.t(m+.5)]
    e.clear(m+.22, m+.28)
    e.clear(m+.5, m+.51, ('FLK',))
    a, b = [g for g in source.longs if g.tick in (e.t(m), e.t(m+.25))]
    e.c.longs.append(Long('SLD', path(a) + path(b)[1:], air='AUR'))
    sweep = [(n.tick/384, *span(n.cell, n.width), False) for n in source.notes
             if e.t(m+.22) < n.tick < e.t(m+.28) and n.trace]
    e.slide(sweep[0][:3], *sweep[1:-1], sweep[-1][:3], ex=True, air='AUL')

# m47.75 and 85.75. Each butterfly is unjudged artwork between
# a pair of gold taps and two ups. Trace both sets of wings,
# including the little separate strokes in the second outline.
for m in (47.75, 85.75):
    e.c.longs = [l for l in e.c.longs if not e.t(m) <= l.tick < e.t(m+.25)]
    e.c.crushes = [q for q in e.c.crushes if not e.t(m) <= q.tick < e.t(m+.25)]
    for g in source.longs:
        if e.t(m) <= g.tick < e.t(m+.25):
            e.c.crushes.extend(trail(g))
    e.clear(m+.25, m+.26, ('FLK',))
    for x in (0, 9):
        e.add('CHR', m+.25, x, 7, air='AIR')

# m54. The three little ornaments are a count on alternate
# holds. Use unjudged strokes so the numbers stay legible.
e.c.crushes = [q for q in e.c.crushes if q.tick // 384 != 54]
for i, x in enumerate((4, 12, 4)):
    write(e, 54 + i/4 + 8/384, 32/384, FIGURES[i+1], x=x, wide=2.3)

# m58.5. Keep the twelve moving ups as a single sweep out and
# back, lifting at the end. At m70 the second pulse is an
# outline of the same hit, with a trace at its longer tip.
e.long(58.5, 12).ex = True
e.cut(70.375, 7)
e.c.longs = [l for l in e.c.longs if l.tick != e.t(70) or l.last == e.t(70.375)]
e.long(70, 7).ex = True
e.c.crushes.extend(trail(next(g for g in source.longs if g.tick == e.t(70) and g.head)))

# m74.875-78. The tiny heads lead the hand out along a guide
# past one trace to a side flick. Keep the other hand tapping
# in the middle throughout the seven sweeps.
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(74.875) <= g.tick < e.t(78):
        pts = path(g)
        pts[-1] = (*pts[-1][:3], True)
        e.cut(g.tick/384, pts[0][1])
        e.clear(g.tick/384, g.last/384+.01, ('FLK',))
        e.c.longs.append(Long('SLD', pts, air='AUL' if pts[-1][1] < 8 else 'AUR'))

# m89-94. Lift on the first and last of each set of three,
# leaving the middle hit down. The wide centre hits in m89
# and 93 are played over the continuous crossing slides.
for m in (89, 90, 91, 93, 94):
    right = m in (89, 91, 94)
    e.air(m, 13 if right else 2, 'AUR' if right else 'AUL')

# m91.75. A single gold head fans into three successive right
# releases and a held left edge. The tiny extensions after
# releases two and three are the tips of those same swipes.
for l in e.c.longs:
    if e.t(91.75) <= l.tick <= e.t(91.75)+1:
        l.points[0] = (e.t(91.75), 5, 6, True)
        l.ex = True
        if l.air == 'AUR':
            tips = [n for n in source.notes if l.last < n.tick <= l.last+12 and n.trace and n.flick == 'R']
            for n in tips:
                l.points.append((n.tick, *span(n.cell, n.width), n is tips[-1]))
e.clear(92.25, 92.55, ('FLK',))

# m97-98.75. All 84 repeated ups cover exactly the same keys.
# Use their original ticks on one line. The next ground hit
# comes 273 ms after the last up.
e.clear(97.01, 98.76, ('FLK',))
e.line(97, 7, 98.75)
for n in source.notes:
    if e.t(97) < n.tick <= e.t(98.75) and n.trace and n.flick == 'U':
        e.plates((n.tick/384, *span(n.cell, n.width), 5))

# m114.625. Both hands can lift on the first and last pairs
# with the middle pair on the ground, 136 ms between attacks.
for k in (5, 11):
    e.air(114.625, k)

# 17-19 and 25-27: alternate the flicks, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x, y in ((17.75, 8, 12), (19.75, 4, 0), (25.75, 12, 12), (27.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 18-26: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((18.75, 8, 12), (20.75, 4, 0), (21.75, 8, 12), (22.25, 8, 12), (22.75, 8, 12),
                (23.75, 4, 0), (24.25, 4, 0), (26.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 53 and 83: alternate the slide releases, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x, y in ((53.5, 12, 11), (83.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 65 and 66: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((65.5, 11, 7), (66, 0, 3)):
    e.line(m, x, m+0.25, y)
# 105-110: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((105.125, 0, 0), (105.5, 11, 11), (106.25, 11, 8), (106.75, 0, 0), (107.125, 11, 11),
                (107.5, 0, 0), (110.25, 0, 4), (110.75, 11, 8)):
    e.line(m, x, m+0.25, y)

# 6: the left stops tapping and takes the new wide strip
# beside the centre tip. Keep its full width under the right taps.
e.handoff(6, 1, 4)
save(e, 766, 32)
