"""好き！雪！本気マジック MASTER"""
from song import *
from copy import copy
from draft import path, trail
e = start()
e.c.lines.clear()

# 0-2: the free hand follows the little guide ripples on
# the ground, with a separate note on the other side.
for m, x, y in ((.75, 11, 8), (1.75, 0, 3)):
    e.cut(m, x)
    e.cut(m+.25, y)
    e.slide((m, x, 5), (m+1/12, y, 5), (m+1/6, x, 5), (m+.25, y, 5))

# 5-9 and the later refrains: the straight guided strokes
# do not require a lift. Use parallel edges and mark the
# interior beats. At 6.75 the opposite hand attacks anew.
def across(m, span, w, xs):
    e.cut(m, xs[0])
    e.cut(m+span, xs[-1])
    e.glide(w, *((m+span*i/(len(xs)-1), x) for i, x in enumerate(xs)), ex=True)

for m in (5, 42, 74):
    across(m, .25, 4, (7, 8, 9, 11, 12))
across(6.5, .25, 4, (12, 11, 9, 8))
e.cut(6.75, 4)
e.cut(7, 0)
e.slide((6.75, 3, 4), (6.75+1/12, 2, 4), (6.75+1/6, 1, 4), (7, 0, 4), ex=True)
across(50, .25, 4, (5, 4, 3, 1, 0))
for m in (16.5, 53.5):
    across(m, .5, 5, (0, 3, 5, 8, 11))
across(77.5, .5, 5, (11, 8, 5, 3, 0))
for m, span, xs in ((28.5, .25, range(0, 13, 2)), (30.5, .25, range(12, -1, -2)),
                    (43.5, .5, range(12, -1, -2))):
    across(m, span, 4, xs)
e.cut(8.75, 5)
across(8.5, .5, 4, (5, 3, 0, 3, 6, 9, 12, 9, 7))
across(45.5, .5, 4, (0, 3, 5, 8, 11, 8, 5, 3, 0))

# 15-16: follow the short hold tips inward, not the
# simultaneous centre taps. Keep the brief outward strokes
# from the other taps at 21, 25 and 44 as flicks.
for m, x, way in ((15.25, 3, 'R'), (15.75, 11, 'L'), (16.25, 3, 'R')):
    e.note(m+1/96, x).flick = way
for m, x, way in ((21.75, 12, 'R'), (25.75, 0, 'L'), (44.25, 3, 'L')):
    e.add('FLK', m+1/96, x, 4, flick=way)

# 18-19: the left hand stays at the edge while the panel
# widens beneath the drawings. Keep the independent taps
# immediately outside that edge and the closing contraction.
steps = []
for i, w in enumerate((5, 7, 8, 9, 11, 12, 13, 5)):
    m = 18+i/4
    e.cut(m, 0)
    steps.append((m, 0, w))
e.slide(*steps, ex=True)

# 34: go from both converging tips back out to the stops,
# then lift. Only the shaking after the ups is decorative.
e.clear(34.42, 34.7)
for x, y in ((0, 0), (11, 11)):
    arm = e.long(34, x)
    arm.points.extend([(e.t(34.4375), y, 5, True), (e.t(34+2/3), y, 5, True)])
    arm.air = 'AIR'
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(34+2/3):
        e.c.crushes.extend(trail(g))

# 35 and 72: let each finger take its half of the shared
# attack and follow the first motion of the branch.
for arm in e.c.longs:
    if arm.tick in (e.t(35.5), e.t(72)):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 40, 41 and 48-49: carry both actual lifts to the next pair.
e.long(40.75, 0).ex = True
for m, x, y in ((40.5, 3, 0), (40.5, 9, 12), (41.5, 3, 0), (41.5, 9, 7),
                (48.5, 0, 0), (48.5, 7, 12), (49.5, 5, 5), (49.5, 12, 12)):
    if e.any(m, x)[3] == 'TAP':
        e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 47: only the two narrow outside arms have judged heads.
# Draw the inner flourishes without two extra presses.
e.place(46+11/12, 0, 0, 4)
for arm in list(e.c.longs):
    if arm.tick == e.t(47) and arm.last == e.t(47.125):
        e.c.longs.remove(arm)
for g in e.source.longs:
    if g.tick == e.t(47) and not g.head and not g.end:
        e.c.crushes.extend(trail(g))

# 55: a stationary pair follows the long lift.
e.clear(55.6, 55.8, ('FLK',))
e.hold(55+2/3, 55.75, 7, 2, ex=True)
e.line(55, 0, 55+2/3, 7)

# 65-66: keep the large moving ribbon intact and make the
# true centre taps readable on the free side.
e.place(65, 4, 3, 3)
e.place(66, 4, 10, 3)
e.kind(68, 11, 'CHR')
e.line(68, 11, 68.25, 11)
e.long(73, 0).ex = True
e.line(72.75, 0, 73, 0)
e.line(72.75, 8, 73, 11)

# 74-75: enter both sides of the loop from the original
# alternating taps. Follow the actual easing through the
# outer pause, then return into the trace-headed zigzags.
e.clear(75, 75.4, ('FLK',))
for src in e.source.longs:
    if src.kind == 'GUIDE' and src.last == e.t(75.5):
        g = copy(src)
        g.points = [(*q[:3], True) for q in src.points if q[0] <= e.t(75.25)] + [src.points[-1]]
        pts = path(g)
        e.cut(g.tick/384, pts[0][1])
        arm = e.long(75.5, pts[-1][1])
        arm.points[:0] = pts[:-1]

# 81: the left flashes mirror the quick right flicks.
# 83: both final traces vanish into the same raised chord.
for i in range(6):
    n = e.note(81+i/6+1/48, (3, 3, 1, 1, 0, 0)[i])
    n.kind, n.flick = 'FLK', 'L'
e.clear(83.75, 84, ('FLK',))

# 17: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x, y in ((17.25, 12, 11), (17.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 22 and 64: carry the left-hand slide releases to the next hits while
# the right hand takes the long notes.
for m in (22.25, 64):
    e.line(m, 0, m+0.25, 0)
# 33: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((33, 0, 4), (33.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 51: hold both lifts up to the next chord.
e.line(51.75, 0, 52, 0)
e.line(51.75, 8, 52, 11)
# 52 and 53: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((52.25, 3, 0), (52.75, 9, 11), (53.25, 3, 0)):
    e.line(m, x, m+0.25, y)

# 60: the second of the mirrored brushes ends on an up
# trace. Lift off it with the independent right gold key.
e.air(60, 0)
save(e, 611, 29)
