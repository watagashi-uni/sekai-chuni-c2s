"""Supernova MASTER"""
from song import *
e = start()
from draft import trail
e.ground()
e.flow()
# 9: one hand sweeps from the left edge to the right one, the whole way.
e.note(8.9583, 0).flick = 'R'

# 21, 27 and 43: both strips meet in the middle and fan out over four
# traces a hand, 24 ms apart, with a flick at the edge. Run through them
# in one motion, as the APPEND does, and put the flick on the end.
for m, left, right in ((21, (21, 0), (21, 12)), (27, (27, 0), (27, 12)), (43, (42.5, 0), (42.75, 5))):
    assert e.clear(m+.21, m+.26, ('FLK',)) == 6
    for head, cells, way in ((left, (4, 3, 1, 0), 'AUL'), (right, (8, 9, 11, 12), 'AUR')):
        arm = e.long(*head)
        t = arm.last
        arm.points.extend((t+i*4, x, 4, i == 4) for i, x in enumerate(cells, 1))
        arm.air = way

# 33: left, right and left bow outwards in turn from the middle, each
# with a strike, while the free hand has a middle key. Hold the inner
# edge of the first two a cell short of the next head.
for m, x, edge in ((33, 5, 7), (33.25, 8, 9)):
    arm = e.long(m, x)
    half = (arm.tick + arm.last) / 2
    for i, (t, a, w, show) in enumerate(arm.points):
        if t <= half: continue
        lo, hi = (max(a, edge), a+w) if edge == 9 else (a, min(a+w, edge))
        arm.points[i] = (t, round(lo, 2), round(hi-lo, 2), show)

# 37: a trace a hand in the middle, 36 ms before the strips at the edges
# whose heads are traces as well. Two hands land and slide apart.
for x, y, w in ((4, 0, 3), (9, 12, 3)):
    e.cut(37, x)
    arm = e.long(37+1/64, y)
    arm.points.insert(0, (e.t(37), x, w, True))
    arm.ex = True

# 40.75: the right hand goes in from its tap and rests on the guide, over
# four traces, while the other one plays beside it.
e.cut(40.75, 12)
e.drop(40+5/6, 7)
e.drop(40+23/24, 7)
e.slide((40.75, 12, 4), *[(40+k/24, 7, 4) for k in (20, 21, 23, 24)])

# 54: every trace here lies on a guide that stands still from its tap.
# Hold, with a step on the beat. The last two taps are followed by guides
# that open to the edges over an empty bar: a drawing, nothing to play.
for m, x, w, beats in ((54, 11, 2, (54.25, 54+1/3)), (54.75, 5, 3, (54+5/6, 55))):
    e.cut(m, x)
    for b in beats:
        e.cut(b, x)
    e.slide((m, x, w), *[(b, x, w) for b in beats])
for g in e.source.longs:
    if g.kind == 'GUIDE' and abs(g.last-e.t(55.75)) < 3:
        e.c.crushes.extend(trail(Long('GUIDE', [(e.t(55), *g.at(e.t(55)), True), g.points[-1]], ease=g.ease[-2:])))

# 32.7083, 36.7083, 48.7083 and 52.7083: a strip crosses the field over
# the other hand's, both are flicked up, and nothing comes before the
# next bar. Both hands stay up until its first pair.
for m, pairs in ((32, ((4, 5), (12, 11))), (36, ((0, 4), (7, 9))), (48, ((5, 5), (13, 11))), (52, ((0, 1), (5, 11)))):
    for x, y in pairs:
        e.line(m+17/24, x, m+1, y)
        # Land on the key's own cells. At 49 the strip lies under the wide key
        # and the two lines keep different ends.
        if m == 48: continue
        t, _, _, h, action = e.c.lines[-1].points[-1]
        e.c.lines[-1].points[-1] = (t, *e.any(m+1, y)[1:3], h, action)

# 13: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(13.5, 0, 13.75, 4)
# 22: carry the paired lifts over the gap to the two new heads.
e.line(22.875, 0, 23, 0)
e.line(22.875, 13, 23, 12)
# 34 and 50: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((34.25, 12, 8), (50, 0, 0), (50.25, 11, 12)):
    e.line(m, x, m+0.125, y)
# 34: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(34.5, 0, 34.75, 5)
e.line(34.5, 12, 34.75)
# 38: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(38.5, 0, 38.75, 0)
# 38: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(38.75, 9, 38.875, 8)
save(e, 457, 28)
