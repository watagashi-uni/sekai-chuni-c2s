"""こわれちゃった！！ EXPERT"""
from song import *
from draft import path, span
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']

# 1 and 104-105: keep both flashes through the last wide
# pulse. Only the second one ends on an upward flick.
first = e.long(1, 7)
first.ex = True
first.points.append((e.t(1.5), 0, 16, True))
last = e.long(104.75, 7)
last.ex, last.air = True, 'AIR'

# 4 and 8: both hands strike and move in parallel. 6 and
# 10 alternate the two hands with two short steps each.
# Start the next hand a key clear of the other strip's tip.
e.c.lines.clear()
for g in guides:
    m = g.tick/384
    if not 4 <= m < 11: continue
    pts = path(g)
    x, y = pts[0][1], pts[-1][1]
    e.cut(m, x)
    e.cut(g.last/384, y)
    if m in (4, 8):
        e.c.longs.append(Long('SLD', pts))
    else:
        mid = e.note(m + 1/16, round((x+y)/2) + 2)
        e.clear(m + 1/384, m + 1/8, ('FLK',))
        middle, tip = {6.125: (10, 9), 10.125: (2, 3)}.get(m, (mid.cell, y))
        e.glide(4, (m, x), (m + 1/16, middle), (m + 1/8, tip))

# 20 and 24-26: keep the fast strokes out to either edge.
# The last pair settles into held traces just 21 ms after
# each strike. Follow the guide straight into the strip.
for m, k in ((26.875, 12), (27, 0)):
    n = e.note(m, 7)
    l = e.long(m + 1/48, k)
    mid = next(p for p in e.source.notes if p.tick == n.tick + 4)
    l.points[:0] = [(n.tick, n.cell, n.width, True),
                    (mid.tick, *span(mid.cell, mid.width), False)]
    e.c.notes.remove(n)
# 30: one fast outward swipe before the narrowing staircase
# opens up again. 33: protect the returning tap after the tip.
e.swipe(30.5, 8, 'R', head='TAP')
e.kind(33.0625, 1, 'CHR')

# 29, 44 and 73: land across the breaks on the first hit.
e.line(29.5, 7, 30, 10)
e.line(44, 7, 44.25, 1)
for k in (1, 12): e.line(73.5, k, 74, k)
e.long(74, 12).ex = True
# 35-36 and 39-40: short holds on one side and four
# lifts on the other. At 77 lift on the right over the
# offbeats played with the left.
for base, k in ((35, 12), (36, 1), (39, 12), (40, 1)):
    for i in range(3): e.air(base + i/4, k)
for i in range(3): e.air(77 + i/4, 12, 'AUR')

# 49-50: the two headless strips take the actual pickups
# at either edge. Both meet on a single up trace just as
# the tempo jumps. Lift once without a flick on either tip.
e.cut(49.75, 1)
e.cut(49.75, 12)
e.cut(50, 7)
left = e.long(49.75, 1)
left.ex, left.air = True, 'AIR'

# 54: keep the four inward sweeps and the wider second pair.
# Give both leftward passes a full last step into the middle.
e.place(54 + 1/6, 6, 5, 5)
e.place(54 + 2/3, 5, 3, 7)
for n in e.c.notes:
    if n.kind == 'FLK' and n.tick // 384 == 54: n.flick = 'LRLR'[n.tick % 384 // 96]

# 81: each gold trace arrives only 30 ms after its overlapping
# strike. Hold through the tiny shift without an extra pickup.
for i, x in enumerate((12, 11, 9, 8)):
    m = 81 + i/4
    e.clear(m, m + 1/16)
    e.hold(m, m + 1/32, x, 4, ex=True)
# 91: the centre guide stays exactly on the narrow strip.
e.cut(91.25, 7)
e.cut(91.5, 7)
e.long(90, 1).points.append((e.t(91.5), 7, 2, True))

# 100-101: leave the left hand down for the three stationary
# runs while the right hand taps. No rubbing beside the taps.
for m, x in ((100.5, 5), (101, 3), (101.5, 0)):
    e.cut(m, x)
    e.clear(m, m + .375, ('FLK',))
    e.hold(m, m + .25, x, 4)
# 103: the last centre hit pulses between two and six keys
# every 64th. Keep the flicker under one stationary finger.
e.clear(103.375, 103.5)
e.slide(*[(103.375 + i/64, 5 if i%2 else 7, 6 if i%2 else 2, i%4 == 0)
          for i in range(9)])

# 7 and 80: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7, 8, 12), (80, 0, 4), (80.375, 12, 8)):
    e.line(m, x, m+0.25, y)
# 14: keep the left hand up from the hold release to the next tap while
# the right follows the long note.
e.line(14.75, 4, 15.125, 5)
# 18: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(18.75, 0, 19, 0)
e.line(18.75, 13, 19)
# 35, 36 and 39: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((35.75, 9, 12), (36.75, 0, 0), (39.75, 9, 8)):
    e.line(m, x, m+0.25, y)
# 38: alternate the flicks over the rests, starting on the right.
for m, x, y in ((38, 9, 12), (38.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 71 and 95: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((71.75, 9, 11), (95.75, 3, 4)):
    e.line(m, x, m+0.25, y)
# 75-87: alternate the releases, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((75.25, 0, 0), (79.25, 11, 12), (83.25, 0, 0), (87.25, 11, 12)):
    e.line(m, x, m+0.375, y)
save(e, 814, 31)
