"""プレデター MASTER"""
from song import *
from draft import span
e = start()

# 1-4 and 50: the first hand sweeps off its moving tip; the
# other hand attacks once and carries on through the trace head.
for m in (1, 2, 3, 4, 50):
    t = e.t(m+.25)
    f = next(n for n in e.c.notes if n.kind == 'FLK' and t < n.tick < t+12)
    f.flick = 'L' if m in (2, 4) else 'R'
    if m in (3, 4, 50):
        n = e.note(m+.25, 8)
        e.c.notes.remove(n)
        l = e.long(m+.28125, 2 if m == 4 else 12)
        l.points.insert(0, (t, n.cell, n.width, True))
        l.ex = True
e.cut(50, 1)
e.long(50, 1).ex = True

# 5-7, 9-12, 33 and 46-48: taps and new short holds are only 96 ms
# past the moving tips on the same keys. Keep the true reattacks.
for m in (5.5, 6.25, 7.25, 46.25, 47.5, 48.5):
    e.long(m, 13).ex = True
for m, x in ((9.25, 5), (10.25, 5), (11.25, 7), (12.25, 7), (33, 5)):
    e.kind(m, x, 'CHR')

# 14 and 16: the two upward traces remain on the outside tips.
# Hold through the brief stationary section and lift together.
for m in (14, 16):
    for x in (0, 11):
        e.cut(m, x)
        e.long(m-1/24, x, end=True).points.append((e.t(m), x, 5, True))
        e.long(m, x, end=True).air = 'AIR'

# 17-18: take each full-width tap on the alternating free side;
# it supplies the missing head. The opposite flick shrinks rapidly
# into the outside trace, keeping the original direction at release.
for i in range(4):
    m = 17.125 + i/4
    e.cut(m, 7)
    l = e.long(m, 8)
    x = 0 if i%2 else 9
    l.points[0] = (l.tick, x, 7, True)
for i in range(7):
    m = 17.25 + i/4 if i < 3 else 18+(i-3)/8
    x = 4 if i%2 else 0
    e.cut(m, x)
    e.slide((m, x, 12), (m+4/384, 8 if x else 0, 8, False),
            (m+8/384, 11 if x else 0, 5), air='AUR' if x else 'AUL')

# 18: the two outside traces finish together. Follow the right
# arm into its trace like the short left stroke alongside it.
e.cut(18+5/6, 12)
e.long(18.5, 10).points.append((e.t(18+5/6), 12, 4, True))

# 21, 30, 38 and 42: tap into a trace-headed hold. The hand
# travelling outward is already down when the flat section begins.
for m, x, y in ((21, 4, 0), (21.25, 8, 12), (30+1/12, 9, 12), (30+1/3, 3, 0),
                (38.5, 5, 1), (38.625, 4, 0), (42.5, 7, 11), (42.625, 8, 12)):
    n = e.note(m, x)
    e.c.notes.remove(n)
    l = e.long(m+(1/24 if 30 <= m < 31 else 4/384), y)
    l.points.insert(0, (n.tick, n.cell, n.width, True))
    l.kind, l.ex = 'SLD', n.kind == 'CHR'

# 32: the centre strike carries the two left traces to the curve.
e.cut(32, 7)
l = e.long(32+2/384, 1)
l.points[:1] = [(e.t(32), 5, 6, True), (e.t(32)+2, 3, 5, False),
                (e.t(32)+4, 0, 4, True)]
l.ex = True

# 40: the three pairs of outward flicks sit inside the tapped
# panels just 24 ms later. Use a single outward lift on each hit.
for m in (40.5, 40.625, 40.75):
    e.clear(m, m+.04, ('FLK',))
    e.note(m, 4).air = 'AUL'
    e.note(m, 11).air = 'AUR'

# 43: the outward stroke enters a trace-headed curve. Lift on
# release, leaving a hand on the strip for its entire duration.
for m, x, y, side in ((43, 3, 0, 'AUL'), (43.25, 8, 11, 'AUR')):
    e.cut(m, 7)
    l = e.long(m+8/384, y)
    l.points[:0] = [(e.t(m), 5, 6, True), (e.t(m)+4, x, 5, False)]
    l.ex, l.air = True, side

# 46-48: a fresh broad tap beside the old tip, two traces, then
# the outgoing arm. Never strike again two or four ticks later.
for m, right in ((46.125, True), (46.375, False), (47.125, False),
                 (47.375, True), (48.125, False), (48.375, True)):
    e.cut(m, 7)
    l = e.long(m+4/384, 8)
    n = next(n for n in e.source.notes if n.tick == e.t(m)+2 and n.trace)
    l.points[:0] = [(e.t(m), 4 if right else 5, 7, True),
                    (n.tick, *span(n.cell, n.width), False)]

# 33: leave the identical centre handoff at 33.75 as a relay.
# The right hand still flicks out of the separate short hold.

# 1, 2 and 3: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((1+11/24, 0, 5), (1+11/24, 9, None), (2+11/24, 0, 4), (2+11/24, 9, None),
                (3+11/24, 0, 5), (3+11/24, 9, None)):
    e.line(m, x, m+0.125, y)
# 2 and 34: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((2.875, 0, 0), (34.5, 9, 8)):
    e.line(m, x, m+0.125, y)
# 22 and 34: carry the left flicks across the gaps to the next taps.
for m, x, y in ((22.25, 4, 0), (34.25, 0, 3)):
    e.line(m, x, m+0.125, y)
# 35: carry the left flick straight up to the next tap.
e.line(35.25, 0, 35.375, 3)
# 39: bring both hands in from the outer flicks to the narrower chord.
e.line(39.75, 0, 39.875, 3)
e.line(39.75, 11, 39.875, 9)

# 22.5: three gold pairs open one step at a time. Flick out along
# both short guides before each new pair of independent strikes.
for i, x in enumerate((3, 1, 0)):
    for y, way in ((x, 'L'), (12-x, 'R')):
        e.add('FLK', 22.5 + i/8 + 1/96, y, 4, flick=way)
# 31: the shorter right and left sweeps lead into the wider ones.
for t, x, way in ((228, 11, 'R'), (244, 1, 'L')):
    e.add('FLK', 31 + t/384, x, 4, flick=way)

# 49.125: strike the seven free keys beside the left release. Slide
# over the trace into the right arm, retaining the tap beside its
# tip.
e.place(49.125, 7, 4, 7)
e.lead_in(49.125, 7, 4, 5)
save(e, 828, 30)
