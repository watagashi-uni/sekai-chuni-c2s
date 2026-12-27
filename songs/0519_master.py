"""夏夜ノ唄 MASTER"""
from song import *
e = start()
from draft import path, stroke
e.ground()
e.flow()

# 1.875 and 11: a tap, then ten and more traces on one spot along
# a guide that twitches sideways at each of them. The finger stays
# down: one SLIDE on the guide, a step on each trace. The first
# ends as the taps go on, the second flicks up off its end.
for m, x, m2, keys, y, w, air in ((1.875, 3, 2.875, (0, 8), 3, 5, ''), (11, 8, 11.75, (5, 16), 5, 8, 'AIR')):
    g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(m) and g.last == e.t(m2))
    traces = {n.tick for n in e.source.notes if n.trace and g.tick < n.tick <= g.last and keys[0] <= n.cell+n.width/2 < keys[1]}
    e.c.longs = [l for l in e.c.longs if not (l.kind == 'HLD' and e.t(m) <= l.tick < e.t(m2) and l.points[0][1:3] == (y, w))]
    e.clear(m, m2+1/384, ('FLK', 'TAP', 'CHR'), (y+w/2-.1, y+w/2+.1))
    if m == 11:
        e.cut(11, 8)
        e.cut(11.75, 8)
    points = {t: (t, a, b, False) for t, a, b, _ in path(g)}
    points.update({t: (t, y, w, True) for t in traces})
    points[e.t(m)] = (e.t(m), x, w, True)
    points[e.t(m2)] = (e.t(m2), x, w, True)
    e.c.longs.append(Long('SLD', [points[t] for t in sorted(points)], air=air))

# 15: each hand flicks up three times on its own side, 0.19 s
# apart, while the other one plays the notes next to it.
e.long(15, 0, end=True).air = 'AIR'
for m, x in ((15+1/12, 0), (15+1/3, 11), (15+5/12, 11)): e.air(m, x)

# 28-30: the pairs of traces run inwards here, unlike 24-27.
for m in (28.25, 28.75, 29.25, 29.75, 30.25, 30.75):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) <= n.tick <= e.t(m+1/64): n.flick = 'L' if m % 1 == .75 else 'R'

# 37: the left arm opens to the middle and is flung back; the
# held keys of the right hand are not part of that swipe.
e.place(37.125, 7, 5, 6)

# 41: the scroll stops for a second and then leaps through eight
# ticks. A firework hangs there, with no head or end: drawn, not
# played. Its sparks are guides of no length.
for g in e.source.longs:
    if e.t(41.47) < g.tick <= e.t(41.5) and not g.head and not g.end:
        (t, x, w, _), (u, y, v, _) = g.points[0], g.points[-1]
        e.c.crushes.append(stroke(t, x+w/2, u, y+v/2, 'YEL' if g.ex else 'AQA'))

# 9 and 10: the second lift stays up over the other hand's tap.
# 11: the left hand is up while the right one follows the guide.
e.line(9.125, 3, 9+11/24, 3)
e.line(10.125, 8, 10+11/24, 11)
e.line(11, 0, 11.75, 0)
e.long(11.75, 0).ex = True

# 6: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(6, 12, 6.25, 12)
# 12: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x, y in ((12.125, 0, 4), (12.875, 12, 12)):
    e.line(m, x, m+0.125, y)
# 13: alternate the hold releases over the rests, starting on the
# right.
for m, x, y in ((13.375, 8, 11), (13.625, 4, 0)):
    e.line(m, x, m+0.125, y)
# 34: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((34+1/3, 0, 4), (34+5/6, 12, 12)):
    e.line(m, x, m+1/6, y)
# 35 and 44: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((35.375, 0, 0), (35.875, 0, 0), (44.875, 12, 8)):
    e.line(m, x, m+0.125, y)
# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43.75, 3, 43+11/12, 4)
# 45: carry the right-hand flicks to the next hits while the left hand
# takes the offbeats.
for m in (45.125, 45.375, 45.625):
    e.line(m, 8, m+0.125, 8)
save(e, 519, 28)
