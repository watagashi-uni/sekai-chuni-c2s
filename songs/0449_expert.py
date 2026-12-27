"""MarbleBlue. EXPERT"""
from song import *
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']
e.c.lines.clear()
# 1, 5, 80 and 81: all four incoming slides have trace
# heads. Carry each approach into the actual curve. The
# first two start on traces, the other two on real taps.
for m, k, end, target, knots in (
        (1, 1, 2, 7, [(1, 1), (1.5, 4)]),
        (5, 8, 6, 13, [(5, 8), (5.5, 11)]),
        (80.25, 12, 81, 13, [(80.25, 12), (80 + 7/12, 7)]),
        (81.25, 1, 81.5, 5, [(81.25, 1), (81 + 1/3, 3)])):
    e.cut(m, k)
    if m == 81.25: e.clear(m, end, ('FLK',))
    l = e.long(end, target)
    l.points[:0] = [(e.t(t), x, 3, True) for t, x in knots]
    l.ex = m in (1, 5)

# 42-45, 50, 86, 96 and 120: these guides begin on floor
# hits, with two short pauses before the wide zigzags. Keep
# each reversal, even when one finger can cover both edges.
for g in guides:
    m = g.tick/384
    if m not in (42.375, 44.375, 50.3125, 86.25, 96.25, 96.75, 120.3125): continue
    x, w = (round(k) for k in g.points[0][1:3])
    e.cut(m, x)
    if m == 42.375:
        e.clear(m, 43.625, ('FLK',))
    else:
        e.cut(g.last/384, round(g.points[-1][1]))
    nodes = [(t/384, round(a)) for t, a, _, _ in g.points]
    if m in (96.25, 96.75): nodes.insert(1, (m + .125, x + 2))
    e.glide(w, *nodes, ex=m == 86.25)

# 49-50, 88-89 and 113: the fast one-way brushes fly
# past the other hand. Keep the tap at the start of each.
for m, k, way in ((88.125, 9, 'R'), (88.5, 6, 'L'), (88.875, 8, 'R'), (89.25, 6, 'L')):
    e.swipe(m, k, way, head='TAP')
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(49.75) < n.tick < e.t(50.3125):
        n.flick = 'R' if e.t(49.9375) < n.tick <= e.t(50.0625) else 'L'

# Give the last flick in each group enough travel to
# register, even if the finger comes off slightly early.
for m, x, end in ((49.875, 7, 6), (50.0625, 5, 6), (50.25, 7, 6)):
    e.place(m, x, end, 4)
for m, x, way, w in ((88.125, 8, 1, 3), (88.5, 5, -1, 3),
                     (88.875, 7, 1, 4), (89.25, 5, -1, 4)):
    for i in (2, 3):
        k = x + i*way
        e.place(m + i/32, k + 1, k, w)
for m in (113, 113.25):
    e.place(m + 1/12, 2, 2, 4)
    e.place(m + 1/8, 1, 0, 3)
# 50: the other hand lands shortly after the brush. Protect
# the start of that strip from an early touch on the way out.
e.long(50.3125, 1).ex = True

# 75, 110 and 119-120: the smaller shifts run up to the
# next hand's pickup. Follow the traces once without rubbing.
for g in guides:
    m = g.tick/384
    if not (75.5 <= m < 76 or 110 <= m < 111 or 119.75 <= m < 120.3): continue
    t, a, w, _ = g.points[0]
    e.cut(m, round(a))
    e.clear(m + 1/384, (g.last + 1)/384, ('FLK',))
    nodes = [(m, round(a))]
    nodes += [(n.tick/384, round(n.cell)) for n in e.source.notes
              if n.trace and t < n.tick <= g.last]
    e.glide(round(w), *nodes, ex=g.ex)

# 8, 97 and 121: these real taps can be caught on release.
e.kind(8.0625, 9, 'CHR')
e.kind(97.5625, 1, 'CHR')
e.kind(121.0625, 1, 'CHR')
# 10, 34 and 36: hold the lifted hand above the curving
# opposite strip and land it on the actual next strike.
e.line(10, 4, 10.375, 4)
for m, k, end in ((34.5, 1, 6), (36.5, 12, 12)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .375, end)

# 123-126: seven pairs of stationary traces. Hold each
# pair in place, releasing in the gaps. Only the last full
# flick at 126.875 draws a tapered line to the left edge.
for i, k in enumerate((3, 5, 8, 11, 3, 7, 11)):
    m = 123.375 + i/2
    n = e.note(m, k)
    e.clear(m, m + .25)
    e.hold(m, m + .125, n.cell, n.width, ex=True)
e.cut(126.875, 7)
e.add('CHR', 126.875, 0, 16)
e.c.lines.append(Line('CHR', [(e.t(126.875), 0, 16, 5, False),
                              (e.t(127), 0, 4, 5, False), (e.t(129), 0, 2, 5, True)]))

# 24, 82, 92, 103 and 106: hold both lifts through the rest. Only the
# side with a new hit needs to land.
for m, x, y in ((24.75, 5, None), (24.75, 8, 8), (82, 5, None), (82, 8, 12), (92.75, 0, None),
                (92.75, 8, 12), (103.75, 0, 0), (103.75, 8, None), (106, 0, 0), (106, 13, None)):
    e.line(m, x, m+0.25, y)
# 26-29 and 35: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((26.375, 0, 4), (27.125, 4, 0), (28.375, 12, 8), (29.125, 8, 12), (35.5, 0, 0)):
    e.line(m, x, m+0.375, y)
# 37: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(37.5, 11, 37.875, 8)
# 38: carry the left flick straight up to the next slide.
e.line(38.625, 0, 38.875, 0)
save(e, 449, 30)
