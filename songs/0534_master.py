"""ワールド・ランプシェード [reunion] MASTER"""
from song import *
from draft import trail
e = start()
# 6: the two double flicks are only 155 ms apart. Both
# hands travel outwards on the first pair and lift together
# on the second. 8: one gold pickup feeds both branches.
for n in e.c.notes:
    if n.tick == e.t(6.125):
        n.kind, n.flick = 'FLK', 'L' if n.cell < 8 else 'R'
for k in (1, 12):
    e.long(8.375, k, end=True).ex = True
    e.line(8.375, k, 8.75, k)

# 12 and 16: the gold traces overlap the original hits
# only 19 ms later. Keep a single attack on each side.
for m, x, y in ((12.125, 5, 3), (12.625, 5, 3), (16.125, 7, 9), (16.5, 7, 9)):
    e.cut(m, x)
    e.cut(m + 1/64, y)
    e.slide((m, x, 4), (m + 1/64, y, 4), ex=True)

# 20: lift both hands and land on the new chord. 26:
# left-hand pulses 233 ms apart, with the other hand free
# for the wide accents.
e.line(20, 1, 20.5, 6)
e.kind(20, 12, 'CHR')
e.line(20, 12, 20.5, 12)
e.long(20.5, 12).ex = True
e.long(26.5, 1, end=True).air = 'AIR'
e.air(26.6875, 4)

# 32, 40 and 69: the original taps move through one trace
# to a trace head in 39 ms. Start on the beat and follow
# through the intermediate position without a second attack.
for m, start, mid, tip in ((32.125, 0, 3, 4), (32.125, 12, 9, 8),
                           (40.375, 7, 9, 12), (69, 5, 8, 11),
                           (69.375, 5, 3, 0), (69.75, 5, 8, 11)):
    n = e.note(m, start)
    a = e.note(m + 1/64, mid)
    l = e.long(m + 1/32, tip)
    l.ex = n.kind == 'CHR'
    l.kind = 'SLD'
    l.points[:0] = [(n.tick, n.cell, n.width, True), (a.tick, a.cell, a.width, False)]
    e.c.notes.remove(n)
    e.c.notes.remove(a)
# 43: each brush goes left from the gold pickup.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(43) < n.tick < e.t(44.125): n.flick = 'L'

# 49-50 and 53-54: the stationary guides on the outer tips
# extend each strip. Keep both narrow taps in the middle.
for g in e.source.longs:
    if g.kind != 'GUIDE' or not e.t(49) < g.tick <= e.t(54): continue
    x = round(g.points[0][1])
    l = e.long(g.tick/384, x, end=True)
    e.cut(g.last/384, x)
    l.points.append((g.last, *l.points[-1][1:3], True))
    for z in trail(g): e.c.crushes.remove(z)

# 70: the centre hold stays down while the outside trace
# heads alternate. Keep the short holds separate and start
# the last one after the wide trace under the middle hand.
for m, k in ((70.28125, 1), (70.53125, 12), (70.78125, 1)):
    e.long(m, k).ex = True
e.cut(70 + 49/64, 1)
e.long(70, 7).points.append((e.t(70 + 49/64), 5, 6, True))

# 18: carry the right-hand hold releases to the next holds while the
# left hand takes the long notes.
for m, x, y in ((18.25, 11, 9), (18.75, 9, 8)):
    e.line(m, x, m+0.25, y)
# 23, 24 and 42: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((23.5, 9, 8), (24.25, 0, 0), (42.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 39, 41 and 45: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((39, 0, 0), (41, 12, 11), (45, 12, 11)):
    e.line(m, x, m+0.25, y)
# 58 and 59: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((58.25, 0, 0), (59.75, 9, 12)):
    e.line(m, x, m+0.25, y)
# 72: hold both lifts up to the next chord.
e.line(72.25, 0, 72.5, 0)
e.line(72.25, 8, 72.5, 9)
# 77 and 78: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((77.25, 12), (77.75, 0), (78.25, 12), (78.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 534, 30)
