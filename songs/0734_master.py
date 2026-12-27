"""プロポーズ MASTER"""
from song import *
from draft import path, stroke
e = start()

# 12: the hold carries a heart with four cracks. Draw its
# outline and the cracks, not the scraps between them.
e.c.crushes = [p for p in e.c.crushes if not e.t(12.25) < p.tick < e.t(12.375)]
for a, b in ((1, 0), (-1, 16)):
    at = lambda k, x: (12+k/384, b+a*x)
    e.draw(at(102, 8), at(102, 6.67), at(108, 4), at(112, 2.67), at(116, 1.33),
           at(121, 1.33), at(125, 2), at(129, 3), at(132, 4), at(132, 5.33),
           at(129, 6.33), at(125, 7.33), at(120, 8), color='BLK')
    for k, x, y in ((113, 2.33, 5.33), (119, 1.33, 5.33)) if a == 1 else ((109, 3.67, 6.67), (117, 1.33, 5.33)):
        e.draw(at(k, x), at(k, y), color='BLK')

# 20-22: one hand stays down on the winding strip from 20.25
# to the up at 22.5. The other joins it for a loop at each
# split. PJSK passes the splits with traces 20 ms apart into
# headless arms, so the arm starts at the split itself.
e.clear(20.25, 20.28, ('FLK',))
e.clear(21, 21.03, ('FLK',))
e.clear(21.75, 21.78, ('FLK',))
main, rest, left = e.long(20.25, 7), e.long(21, 7), e.long(20+2/96+.25, 1)
main.points += rest.points[1:]
e.c.longs.remove(rest)
main.points[:1] = [(main.tick, 8, 3, True)]
main.points = [p for p in main.points if not main.tick < p[0] < e.t(20.3)]
main.ex = True
def fork(arm, m, x, y):
    arm.points[0] = (*arm.points[0][:3], False)
    arm.points[:0] = [(e.t(m), x, 3, True), (e.t(m)+4, y, 3, False)]
    arm.ex = True
fork(left, 20.25, 5, 4)
fork(e.long(21+2/96, 12), 21, 8, 9)
left, right = e.long(21.75+2/96, 1), e.long(21.75+2/96, 12)
fork(right, 21.75, 8, 9)
main.points += [(e.t(21.75)+4, 4, 3, False), (*left.points[0][:3], False), *left.points[1:]]
main.air = left.air
e.c.longs.remove(left)

# 26 and 36: the narrow middle key of each swipe.
for m, x, way in ((26.25, 11, 'R'), (36.75, 3, 'L')):
    n = e.note(m+1/128, x)
    n.kind, n.flick = 'FLK', way

# 35-36: each shaking arm widens on the next two beats under
# the same hand, a step each. Only 36.125 opens to more than
# twice the tail, over the free hand's side: that hand strikes it.
arm, wide = e.long(36, 13), e.long(36.125, 13)
arm.points += [(wide.tick+2, *wide.points[0][1:3], False)] + wide.points[1:]
arm.air = wide.air
e.c.longs.remove(wide)
e.add('CHR', 36.125, 5, 6)

# 43-44: both hands run in, then burst outwards from the
# meeting point, later and wider each time. The up belongs to
# the two tails. Swipe each half outwards, 30 ms apart.
for m, outs in ((43.125, (3,)), (43.5, (6,)), (43.875, (9,)), (44.25, (6, 12)), (44.625, (3, 9, 15))):
    e.clear(m, m+1/24, ('FLK',))
    for k in outs:
        x, w = {0: (0, 5), 6: (3, 5), 12: (5, 3)}[outs[-1]-k]
        e.add('FLK', m+k/384, x, w)
        e.add('FLK', m+k/384, 16-x-w, w)
    arms = sorted((l for l in e.c.longs if l.last == e.t(m) and l.tick == e.t(m-.125)), key=lambda l: l.points[0][1])
    arms[0].air, arms[1].air = 'AUL', 'AUR'

# 50-54: three shaking holds, each struck by one hand while
# the other flicks off the last one. Two silent outlines grow out
# of each strike: start them on its keys and keep them apart, not
# chained into one strip that jumps across the middle.
for a, x in ((50.625, 8), (52.125, 4), (53.625, 8)):
    e.cut(a, x)
    e.c.longs = [l for l in e.c.longs if l.tick != e.t(a) or l.kind != 'SLD']
    for g in e.source.longs:
        if g.kind == 'SLD' and 0 <= g.tick-e.t(a) <= 1:
            pts = path(g)
            pts[:1] = [(e.t(a), x, 4, True), (e.t(a)+2, *pts[0][1:3], False)]
            e.c.longs.append(Long('SLD', pts))
e.cut(52.125, 9)
e.cut(53.625, 5)

# 56-59: up to five held outlines run over the very same bends
# before they part at 57.73 and 59.23. Set the silent bends of
# each a hair apart, so that every strip keeps its own end.
for k, arm in enumerate(l for l in e.c.longs if l.kind == 'SLD' and e.t(56.25) <= l.tick < e.t(59)):
    arm.points = [p if p[3] else (p[0], round(p[1]+k/100, 3), round(p[2]-k/50, 3), False) for p in arm.points]

# 50-59: the opening flick of every phrase goes up over the
# half beat to the next key of that hand.
e.kind(50.625, 4, 'CHR')
for m, x, y in ((50.625, 4, 3), (52.125, 9, 8), (53.625, 5, 3), (57.75, 1, 4), (59.25, 14, 12)):
    e.line(m, x, m+.25, y)

# 61-62: the up lies on the tail of the first strip. Both
# strips are covered with small bricks: one stroke for each.
e.cut(61.875, 13)
e.long(61.875, 13, end=True).air = 'AIR'
for g in e.source.longs:
    if g.kind == 'HLD' and not g.head and not g.end and e.t(61.5) < g.tick < e.t(62.25):
        t, x, w, _ = g.points[0]
        t = round((t+g.last)/2)
        e.c.crushes.append(stroke(t, x+.33, t, x+w-.33, 'BLK'))

# 7, 9 and 10: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((7.875, 0, None), (7.875, 11, 12), (9.375, 4, 4), (9.375, 8, None), (10.875, 0, 0),
                (10.875, 11, None)):
    e.line(m, x, m+0.125, y)
# 8, 11, 14, 31 and 39: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((8.625, 0, 0), (11.625, 12, 11), (14.25, 11, 12), (14.625, 0, 0), (31.5, 0, 0),
                (39.75, 0, 0)):
    e.line(m, x, m+0.125, y)
# 40: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(40.125, 11, 40.25, 12)
# 62 and 63: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((62.625, 8, 7), (63, 12, 9), (63.75, 0, 1)):
    e.line(m, x, m+0.125, y)

# 42.375: the two vibrating arms exactly divide the gold
# key. Play the accent once across both heads and lift together.
e.cut(42.375, 5)
for x in (5, 8): e.long(42.375, x).ex = True
save(e, 734, 29)
