"""Flyway APPEND"""
from song import *
e = start()
# 35.5: two more broad slides open from the middle, over the four that are held. The left one has no
# head and no end in PJSK and became a drawing: it is the mirror of the right one, a hand each. The
# critical trace flicked up where they all end: the two hands lift from them.
e.c.crushes = [z for z in e.c.crushes if not e.t(35.49) <= z.tick <= e.t(36.01)]
right = e.long(35.5, 8)
left = Long('SLD', [right.points[0]] + [(t, 16 - c - w, w, shown) for t, c, w, shown in right.points[1:]], ex=True)
right.ex = True; e.c.longs.append(left); right.air = left.air = 'AIR'
e.cut(36, 8)
# 49.5-50, 59: slides that shake from side to side every 6 to 8 ticks: they stay where they are
for key in (1, 14):
    l = next(l for l in e.c.longs if l.last == e.t(50.5) and l.points[-1][1] <= key < sum(l.points[-1][1:3]))
    l.points = [q for q in l.points if not e.t(49.51) < q[0] < e.t(49.99)]
l = e.long(59, 12); l.kind, l.points = 'HLD', [(l.tick, 11, 4, True), (l.last, 11, 4, True)]
# 50.5: the guide only leads the hand from the slide's end over the three notes: not drawn
e.c.crushes = [z for z in e.c.crushes if not e.t(50.49) <= z.tick < e.t(50.8)]
save(e, 310, 30)
