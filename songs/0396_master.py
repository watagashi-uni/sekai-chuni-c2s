"""東京テディベア MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# m15.9375 and 95.9375. The release runs straight along a
# short guide to an outside flick as the other hand starts
# the opposite slide. Follow the two traces and lift at the tip.
for m, side in ((16, 'R'), (96, 'L')):
    l = e.long(m-1/16, 8, end=True)
    for n in source.notes:
        if e.t(m)-24 < n.tick <= e.t(m) and n.trace:
            l.points.append((n.tick, *span(n.cell, n.width), bool(n.flick)))
    l.air = 'AU'+side
    e.clear(m-1/16, m+.01, ('FLK',))
    e.c.crushes = [q for q in e.c.crushes if q.tick < e.t(m)-24 or q.tick >= e.t(m)]

# m30 and 110. The two quick outside traces belong to the
# free hand, separate from the moving strip. Keep both flicks.

# m36-37. The centre swipe is on the hand that starts the
# next slide. The other hand takes the following centre up.
e.air(36.75, 7, 'AUL')
e.air(37.75, 7, 'AUR')

# m38.875. Left sweeps right towards the shaking strip.
# Keep both steps. At m46, 85 and 86 the 37 ms guides run
# inwards, even where both traces are on the same side.
e.note(38+342/384, 5).flick = 'R'
e.add('FLK', 38+348/384, 7, 5, flick='R')
for m, side in ((46.875, 'L'), (85.5, 'R'), (85.625, 'L'), (86.875, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m)+12:
            n.flick = side

# m39, 47 and 87. A full gold flick also starts a headless
# curve. Give the free half to the swipe and keep the gold
# slide on the original keys under the opposite hand.
for m, k, x in ((39.875, 13, 0), (47.875, 2, 7), (87.875, 13, 0)):
    e.long(m, k).ex = True
    e.place(m, k, x, 9)

# m51-52. The whole sweep crosses a continuous centre slide.
# Keep that slide on its original path. The four traces
# in each direction belong to the moving hand alone.
e.long(51.25, 1).points = path(next(g for g in source.longs if g.tick == e.t(51.25)))
for m, side in ((51.875, 'L'), (52.875, 'R')):
    e.clear(m, m+.07)

    for n in source.notes:
        if e.t(m) <= n.tick <= e.t(m) + 24:
            e.add('FLK' if n.trace else 'CHR', n.tick/384, *span(n.cell, n.width),
                  flick=side if n.trace else '', air='AU'+side if n.tick == e.t(m)+24 else '')
# m62.5 and 79.5. Right and left can alternate on these wide
# flicks. The switch at 79.875 is an instantaneous scroll.
e.air(62.5, 12, 'AUR')
e.air(79.5, 10, 'AUR')

# m62.875 and 74.5. The two forks share one head before
# spreading apart. Use matching gold heads for both branches
# and keep the tap to the right of the narrow stem at 74.875.
for l in e.c.longs:
    if l.tick in (e.t(62.875), e.t(74.5)):
        l.ex = True

# m91 and 92. The outside gold runs to the new centre
# slide in 37 ms. Take the intermediate trace on the way
# and retain the original head as a visible relay point.
for m, k in ((91.875, 12), (92.875, 2)):
    a = e.note(m, k)
    b = e.note(m+6/384, 6 if k == 2 else 10)
    l = e.long(m+12/384, 7)
    l.points[:0] = [(a.tick, a.cell, a.width, True), (b.tick, b.cell, b.width, False)]
    l.ex = True
    e.c.notes.remove(a)
    e.c.notes.remove(b)

# 16-19: sustain the flicks over the offbeats on the other side. Land
# on the next slide for that hand.
for m, x, y in ((16.625, 0, 0), (17.5, 0, 4), (18.625, 12, 9), (19.5, 12, 7)):
    e.line(m, x, m+0.25, y)
# 20-22 and 100-102: sustain the slide releases over the long notes on
# the other side. Land on the next tap for that hand.
for m, x in ((20, 9), (22, 0), (100, 0), (102, 9)):
    e.line(m, x, m+0.25, x)
# 24, 104 and 108: hold both flicks up to the next chord.
for m, x, y in ((24, 0, 0), (24, 11, 7), (104, 0, 5), (104, 11, 11), (108, 0, 0), (108, 11, 7)):
    e.line(m, x, m+0.25, y)
# 81-84: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x in ((81.25, 0), (82.25, 11), (83.25, 0), (84.25, 11)):
    e.line(m, x, m+0.25, x)
# 96-99: sustain the flicks over the offbeats on the other side. Land
# on the next slide for that hand.
for m, x, y in ((96.625, 12, 9), (97.5, 12, 7), (98.625, 0, 0), (99.5, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 396, 31)
