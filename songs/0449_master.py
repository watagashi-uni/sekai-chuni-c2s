"""MarbleBlue. MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# 8: the intervening sixteenths need both hands. Lift on the wide
# release and then on the closing pair at 8.875. Keep all the accents.
for m in (8.25, 8.5): e.air(m, 1, '')

# 18, 20 and 22: slow narrow runs across the hand holding the centre.
# None of these taps lifts. Follow each trace, including the turn at
# 22.375, without putting an aerial action into the 0.6x scroll.
# 110 is the same arrangement at speed, twice out and back.
e.c.lines.clear()
for m in (18, 20, 22, 110):
    end = m + (1 if m == 110 else .875)
    notes = [n for n in source.notes if e.t(m) <= n.tick <= e.t(end)]
    for n in (notes[0], notes[-1]):
        x, w = span(n.cell, n.width)
        e.cut(n.tick / 384, x)
    e.slide(*((n.tick / 384, *span(n.cell, n.width),
               n in (notes[0], notes[-1]) or m == 22 and n.tick == e.t(22.375)
               or m == 110 and n.tick % 96 == 0) for n in notes), ex=m == 110)
    if m in (18, 110):
        centre = e.long(m, 8)
        centre.kind = 'HLD'
        centre.points = [centre.points[0], centre.points[-1]]

# 26 and 28: the actual trace flicks rub along the widening edge.
# Keep the moving strips and the taps beyond each edge.
# 42.5-45 and 86.25: the narrow traces move one or two lanes every
# 76 ms. Carry them continuously, including the two-key steps. Preserve
# the fresh strike at 43 and the other hand's hold at 86.
for m, end in ((42.5, 42.9375), (43, 43.4375), (44.5, 44.9375), (86.25, 86.9375)):
    notes = [n for n in source.notes if e.t(m) <= n.tick <= e.t(end)]
    e.clear(m, end + .01)
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n in (notes[0], notes[-1]))
              for n in notes), ex=True)
# 45: three right accents, then three left. Lift on the first and
# last in each group, 404 ms apart. The other hand has the taps.
e.air(45, 8, 'AUR')
e.air(45 + 1/3, 13, 'AUR')

# 49-50, 113 and 119-120: repeated leftward brushes in groups of
# two or three traces. The pickups on the right also move left.
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if any(e.t(a) < n.tick < e.t(b) for a, b in ((49.75, 50.375), (113, 113.5), (119.75, 120.375))):
        n.flick = 'L'
# 70-71: the 101 ms gold strikes need both hands. Lift at the ends
# of the two six-note groups and the two three-note groups.
e.air(70.5, 6, '')
e.air(71.25, 6, '')
e.air(70 + 5/12, 12)
e.air(71 + 1/6, 12)

# 72.5-74: each side flick starts a headless slide that immediately
# pulls away to that side. Keep the real rub and protect the head.
for m, k in ((72.5, 13), (73, 2), (73.5, 13), (73.6875, 2), (73.875, 13), (74, 2)):
    e.long(m, k).ex = True
# 74.375-74.875: one hand lifts off the outer tap and the other
# sweeps from the inner gold tap through three traces in 57 ms.

for m, way in ((74.375, 'R'), (74.625, 'L'), (74.875, 'R')):
    e.clear(m, m + .05, ('FLK',))
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m) + 18:
            e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
# 80: the compact strokes reverse twice beside the right strip.
# At 81.25 the free hand runs back to the right.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(80.25) <= n.tick <= e.t(81.42):
        n.flick = 'R' if e.t(80.5) < n.tick <= e.t(80.75) or n.tick >= e.t(81.25) else 'L'
# 82 and 99.75: the central up flick is simultaneous with the outer
# slide release. Take it with the left hand while the right lifts.
for m in (82, 99.75):
    n = e.note(m, 7)
    n.kind, n.air, n.flick = 'CHR', 'AIR', ''

# 87: a genuine rightward flick with an empty guide to the next
# right tap. Land there instead of holding over any later taps.
e.cut(87, 2)
e.add('CHR', 87, 0, 11)
e.line(87, 3, 87.5, 14)

# 100: the zero-length hold starts the broad flash. The trace one
# tick after its release needs no extra strike. Preserve the fan of
# four distinct guides in the speed jump, each closing at its own tick.
e.cut(100, 14)
e.cut(103, 7)
l = e.long(100, 14)
l.points[-1] = (e.t(103), 14, 2, True)
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(102) <= g.tick <= e.t(102) + 1:
        e.c.crushes.extend(trail(g))
# 126.875: the last full-width left flick leaves a taper to the
# left edge. Start the line only here, after the slow part has ended.
e.cut(126.875, 5)
e.add('CHR', 126.875, 0, 16)
e.c.lines.append(Line('CHR', [(e.t(126.875), 0, 16, 5, False),
                              (e.t(127), 0, 4, 5, False), (e.t(129), 0, 2, 5, True)]))

# 8: hold both flicks up to the next chord.
e.line(8.875, 0, 9.5, 0)
e.line(8.875, 11, 9.5, 11)

# 16: flick right from the tip of the trace sweep. The left hand can
# start the broad strip on that same beat.
e.air(16, 11, 'AUR')
save(e, 449, 33)
