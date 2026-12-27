"""最愛人生ランナー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m9, 21, 25, 28, 32, 39, 49, 64 and 71: each tiny guide
# is one swipe. Give both hands the direction of travel even
# where the second trace is gold and very close to the tap.
for g in source.longs:
    if g.kind == 'GUIDE' and g.last-g.tick == 6:
        a = span(*g.points[-1][1:3])[0]
        n = e.note(g.last/384, a)
        n.kind, n.flick = 'FLK', 'R' if g.points[-1][1] > g.points[0][1] else 'L'
e.note(49+49/64, 10).flick = 'L'

# m26 and 62: all the pulses sit on one stationary guide.
# The first begins with a tap, the second continues the slide
# already held there, without any new attack in between.
for m in (26, 62):
    e.clear(m, m+.8)
    e.drop(m+.125, 7)
    e.drop(m+.625, 7)
    pts = [(n.tick, 7, 2, True) for n in source.notes
           if e.t(m) < n.tick <= e.t(m+.75) and n.trace]
    if m == 26:
        e.c.longs.append(Long('SLD', [(e.t(m), 7, 2, True)] + pts))
    else:
        e.long(61.75, 10).points.extend(pts)

# m29-30: gold taps start the two short holds. m35 and 67:
# lift outwards at the end of each oscillating gold sweep.
for m, x in ((29.875, 1), (30.875, 13)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x, way in ((35.75, 12, 'AUR'), (67.75, 3, 'AUL')):
    l = e.long(m, x)
    l.ex, l.air = True, way

# m36-43, 48 and 68-75: critical traces on unjudged strip
# ends are the releases themselves. The simultaneous taps
# on different keys and all genuine side flicks remain.
for g in source.longs:
    if g.kind != 'SLD' or g.end:
        continue
    a, w = span(*g.points[-1][1:3])
    if any(n.tick == g.last and n.trace and not n.flick
           and span(n.cell, n.width) == (a, w) for n in source.notes):
        e.c.notes[:] = [n for n in e.c.notes
                        if (n.tick, n.cell, n.width) != (g.last, a, w)]

# m48: lift the middle with the left, leaving the right
# available for the two outside taps and the second lift.
# m48 and 53: a single central attack opens into two arcs.
e.long(47.625, 7).air = 'AIR'
for m, x in ((48.5, 7), (48.75, 1), (48.75, 14), (53.5, 7)):
    e.cut(m, x)
for l in e.c.longs:
    if l.tick in (e.t(48.5), e.t(48.75), e.t(53.5)):
        l.ex = True

# m54-60: strike the gold half while the opposite hand lifts.
# The strip immediately widens to its original full width.
# The free hand walks inward three keys per trace in 167 ms.
# The later accents at m59 and 61 are over the held strip.
for m, x in ((54, 1), (56, 13), (58, 1), (60, 13)):
    tap = e.note(m, x)
    e.cut(m, x)
    l = e.long(m, x)
    l.points[:1] = [(e.t(m), tap.cell, tap.width, True), (e.t(m)+1, 0, 16, False)]
    l.ex = True
    x = 14 if x == 1 else 1
    n = e.note(m+.375, x)
    e.clear(m+.375, m+.51)
    step = 3 if n.cell == 0 else -3
    e.slide(*((m+.375+i/16, n.cell + step*i, n.width) for i in range(3)))

# m82: two tiny decorative arcs flash above the gold attack.
for g in source.longs:
    if g.tick == e.t(82.75):
        e.draw(*[(t/384, x+w/2) for t, x, w, _ in g.points], color='YEL')

# 2 and 4: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((2, 8, 8), (4, 0, 3)):
    e.line(m, x, m+0.25, y)
# 3, 5, 15, 17, 79 and 81: sustain the slide releases over the long
# notes on the other side. Land on the next tap for that hand.
for m, x, y in ((3.125, 9, 11), (5.125, 1, 0), (15.125, 1, 0), (17.125, 9, 11), (79.125, 0, 0),
                (81.125, 9, 9)):
    e.line(m, x, m+0.25, y)
# 3, 79 and 81: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((3.75, 12, 11), (79.75, 0, 0), (81.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 5 and 63: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((5.75, 0, 0), (5.75, 9, 11), (63.75, 0, 0), (63.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 7: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(7.75, 9, 8, 11)
# 54-60: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((54.875, 11, 8), (56.875, 3, 0), (58.875, 11, 8), (60.875, 1, 0)):
    e.line(m, x, m+0.375, y)
save(e, 689, 31)
