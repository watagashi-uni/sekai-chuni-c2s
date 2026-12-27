"""とびだせ！わんだぴょい MASTER"""
from song import *
from draft import path
e = start()
# 12: the crossing lifts outwards and comes back in on the
# gold pair. The critical traces 27 ms later are one swipe
# off each of those keys, not a second chord.
for x, y, z, way in ((0, 3, 0, 'L'), (12, 9, 12, 'R')):
    e.line(12.5, x, 12.75, y)
    n = e.note(12.75+1/64, z)
    n.kind, n.flick = 'FLK', way

# 14: two tips shrink for 0.1 s on the arm that is still
# held. The mirrored 13.5 has none: no broken black ticks.
e.c.crushes = [p for p in e.c.crushes if not e.t(14.5) < p.tick < e.t(14.75)]

# 28-29: both hands jump off the pair after the shaking arms.
for x, y in ((0, 0), (8, 12)):
    e.line(28.75, x, 29, y)
e.long(29, 1).ex = True

# 32 and 33: the upward trace flick lies on both tails that
# meet there. Lift off the tails.
e.cut(32.75, 4)
e.cut(33.75, 12)
for l in e.c.longs:
    if l.last in (e.t(32.75), e.t(33.75)) and l.tick >= e.t(32.25):
        l.air = 'AIR'

# 34: both hands swing right out of the hold and the slide,
# straight into the next two heads.
for t in (34+44/96, 34+46/96):
    for n in e.c.notes:
        if n.kind == 'FLK' and abs(n.tick-e.t(t)) <= 1:
            n.flick = 'R'
for x in (4, 12):
    e.long(34.5, x).ex = True

# 43-44: two hops of both hands, then the ordinary taps stay
# down on the shaking guides. Keep the shake as PJSK draws it,
# with a step on every second trace.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(44)]
for x in (3, 9):
    e.cut(44, x)
    e.cut(44.5, x)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(44):
        e.c.longs.append(Long('SLD', [
            (t, round(x) if (t-g.tick)%24 == 0 else x, round(w) if (t-g.tick)%24 == 0 else w, (t-g.tick)%24 == 0)
            for t, x, w, _ in path(g)], ex=True))
for x, y, z in ((0, 1, 3), (9, 9, 9)):
    e.kind(43.5, x, 'CHR')
    e.line(43.5, x, 43.75, y)
    e.line(43.75, y, 44, z)

# 48-49: each critical sweep crosses the held middle in 27 ms,
# from alternate sides. Swipe the way it travels.
for m, x, way in ((48.0625, 1, 'R'), (48.25, 11, 'L'), (48.4375, 1, 'R'),
                  (48.625, 11, 'L'), (48.8125, 0, 'R'), (49.0625, 14, 'L'),
                  (49.25, 0, 'R'), (49.4375, 14, 'L'), (49.625, 0, 'R')):
    e.note(m, x).flick = way
# The held middle opens smoothly from 6 to 14 keys. Its steps
# sit on PJSK's own edges, not on the keys of each sweep.
arm = e.long(48, 5)
src = next(g for g in e.source.longs if g.tick == e.t(48) and g.kind != 'GUIDE')
steps = {0: 5, 27: 5, 99: 5, 171: 5, 243: 5, 315: 5, 411: 4, 483: 3, 555: 3, 627: 2, 696: 1}
arm.points = sorted(
    [(e.t(48)+t, x, 16-2*x, True) for t, x in steps.items()] +
    [(e.t(48)+t, *(round(v, 3) for v in src.at(e.t(48)+t)), False)
     for t in (360, 384, 435, 459, 507, 531, 579, 603, 651, 675)])

# 51: the still guide keeps the joined hands down. Its traces
# are the steps of one arm, not new gold holds.
e.clear(51.01, 51.51, ('FLK',))
for m in (51+7/96, 51+31/96):
    e.drop(m, 7)
arm = e.long(50, 0)
arm.points.extend((e.t(m), 7, 2, True) for m in (51+7/96, 51.125, 51+19/96, 51+31/96, 51.375, 51.5))
# 0-3, 44-47 and 68: pairs of flicks 0.21 s apart, nothing between
# them: both hands go up twice. The slides that end just before the
# pairs at 28.75 and 68.625 lift off their tails as well.
for m in (0, 1, 2, 3):
    e.air(m, 2, 'AUL')
    e.air(m, 13, 'AUR')
for m, x, y, out in ((44.625, 3, 12, False), (45, 6, 14, True), (46, 1, 9, True), (47, 5, 14, True), (68.625, 3, 12, True)):
    e.air(m, x, 'AUL' if out else 'AIR')
    e.air(m, y, 'AUR' if out else 'AIR')
for m in (28.625, 68.5):
    for l in e.c.longs:
        if l.last == e.t(m): l.air = 'AIR'
# 9 and 10: three side flicks by one hand while the other one walks
# the single keys beside them.
for m in (9, 9.125): e.air(m, 1, 'AUL')
for m in (10, 10.125): e.air(m, 15, 'AUR')

# 11 and 24: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((11.5, 12), (24, 0)):
    e.line(m, x, m+0.25, x)
# 24 and 61: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((24.25, 11, 9), (61.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 29 and 30: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((29, 12, 11), (30, 0, 0)):
    e.line(m, x, m+0.25, y)
# 31, 33, 41, 62 and 63: sustain the flicks over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((31.75, 4, 0), (33.25, 0, 1), (41.75, 1, 3), (62, 0, 4), (63, 8, 8)):
    e.line(m, x, m+0.25, y)
# 32: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(32.25, 8, 32.5, 12)
# 39: keep the left hand up from the flick to the next slide while the
# right takes the two taps.
e.line(39.25, 0, 39.5, 0)
# 62 and 63: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((62.25, 8, 8), (63.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 660, 29)
