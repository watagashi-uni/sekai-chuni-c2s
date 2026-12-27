"""それでも僕らは歌うことをやめない MASTER"""
from song import *
from draft import path, trail

e = start()
e.c.lines.clear()
e.c.crushes.clear()

# m0: all four traces fit under one finger before the right
# hand starts. Don't rub into an extra hold head.
e.cut(.75, 6)
e.drop(.875, 6)
e.hold(.75, 1, 5, 3, ex=True)

# m1-2: follow the two tap-led guides, keeping the original
# easing around their outer loops and crisp inner zigzags.
# The last three up traces span 165 ms: show their beats on
# the same held lane and lift once at the end.
for m, x in ((1, 8), (1.625, 3), (2, 11), (2.75, 5)):
    e.cut(m, x)
for m, nodes in ((1, [(1, 8), (1.375, 13), (1.625, 8), (1.75, 11), (1.875, 8), (2, 11)]),
                 (1.625, [(1.625, 3), (1.75, 5), (1.875, 3), (2, 5), (2.375, 0), (2.625, 5)])):
    g = next(g for g in e.source.longs if g.tick == e.t(m) and g.kind == 'GUIDE')
    knots = [(e.t(t), x, 3, True) for t, x in nodes]
    points = path(Long('SLD', knots, ease=g.ease))
    if m == 1.625:
        points.extend([(e.t(2.6875), 5, 3, True), (e.t(2.75)-2, 5, 3, False),
                       (e.t(2.75), 4, 5, True)])
    e.c.longs.append(Long('SLD', points, air='AIR' if m == 1.625 else ''))

# m4: the hand sweeps out, then narrows slowly across three
# traces on the way back. Mark the turn at the old release.
e.clear(4.25, 4.51, ('FLK',))
e.long(4, 0).points.extend([(e.t(4.25), 5, 6, True), (e.t(4.5), 0, 3, True)])

# m14, 16, 18: the little teeth alternate within reach of a
# stationary finger. Preserve every corner on the held hand.
for start, tip, end, x, dx in ((13.875, 14.125, 15, 0, 1), (15.875, 16.125, 16.375, 12, -1),
                              (16.5, 16.625, 16.875, 8, -1), (17.875, 18.125, 18.875, 4, -1)):
    e.drop(start, x)
    e.clear(tip, end + .01, ('FLK',))
    e.slide((start, x, 4), *((tip+i/8, x + (i%2)*dx, 4) for i in range(round((end-tip)*8)+1)))

# m29-31: the three smaller gold arcs curl back into the wide
# slide. Only the gold trace at the foot of each one is played.
for g in e.source.longs:
    if g.kind == 'GUIDE' and 29 <= g.tick/384 < 32:
        e.c.crushes.extend(trail(g, color='YEL'))

# m35-36: brush left onto the centre gold head. Follow the
# narrowing and pulse in the guide. The triplet of up traces
# at the end has the same timing as m2.
e.note(35 + 7/48, 8).flick = 'L'
e.cut(35 + 1/6, 8)
e.cut(36.75, 8)
g = next(g for g in e.source.longs if g.tick == e.t(35 + 1/6))
nodes = [(t, x, w, True) for t, x, w, _ in g.points[:3]]
nodes += [(e.t(t), 7, 2, True) for t in (36.625, 36.6875)]
points = path(Long('SLD', nodes, ease=g.ease))
points.extend([(e.t(36.75)-2, 7, 2, False), (e.t(36.75), 5, 6, True)])
e.c.longs.append(Long('SLD', points, ex=True, air='AIR'))

# m38: keep the broad return on the original held keys. m44
# and m71: the short sweeps after the tips stay on flicks.

# 2: carry the left slide release inwards to the next tap.
e.line(2.75, 4, 3, 8)
# 25 and 27: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m in (25.25, 27.25):
    e.line(m, 11, m+0.25, 12)
# 25, 26 and 48: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((25.75, 11, 8), (26.25, 0, 4), (48.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 26: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(26.75, 0, 27.125, 3)
# 41: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(41, 0, 41.25, 0)
# 46 and 59: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((46.25, 0, 0), (46.25, 8, None), (59, 0, 4), (59, 9, None)):
    e.line(m, x, m+0.25, y)
# 47, 49 and 50: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((47.25, 0, 1), (47.75, 0, 0), (49.25, 0, 1), (49.75, 0, 0), (50.25, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 524, 30)
