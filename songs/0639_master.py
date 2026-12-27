"""マリオネットダンサー MASTER"""
from song import *
from draft import path
e = start()
# 1 and 3: the two short sweeps cross the middle, left on 1
# and right on 3. 41 and 45: the outer hold is dragged
# across the field, to the flick on the far side.
for a, b, way in ((1.3, 1.4, 'L'), (3.3, 3.4, 'R'), (41.95, 41.97, 'R'), (45.95, 45.97, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(a) <= n.tick <= e.t(b): n.flick = way
e.long(41.875, 0).air = ''

# 4 and 10: two arms open from one head. Each hand takes its
# half of it.
for m, right_x in ((4.4583, 12), (10.375, 11)):
    e.cut(m, 5)
    for arm in e.c.longs:
        if abs(arm.tick - e.t(m)) <= 1:
            right = max(q[1] for q in arm.points) >= right_x
            arm.points[:1] = [(arm.tick, 8 if right else 5, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
            arm.ex = True

# 11: the headless pieces on the hold spell a question mark.
e.c.crushes = [p for p in e.c.crushes if not e.t(11) <= p.tick < e.t(11.125)]
write(e, 11, 1/384,
      [arc(0, 23, 2.3, 8, 1, -.4, 8) + [(.4, 14), (0, 12)],
       arc(0, 3.5, 1.3, 3, 0, 2, 8)], x=8)

# 11: both hands sweep out of the middle straight into the
# outer holds.
for x in (0, 12): e.long(11.875, x).ex = True

# 14: six real wide strikes, each much wider than the thin stem
# it leaves. Nothing judges the end of a stem, so the draft ran
# all six into one strip. Every strike gets its head back, on
# the cells that the stem before it does not end on. The stems
# of one hand stop 3 ticks early, or the next head joins them.
bars = sorted((l for l in e.c.longs if e.t(14.2) < l.tick <= e.t(14.5) and l.points[0][2] > 8), key=lambda l: l.tick)
for l, (x, w) in zip(bars, ((3, 13), (0, 12), (5, 8), (0, 8), (8, 8), (0, 9)), strict=True):
    l.points[0] = (l.tick, x, w, True)
for l in (bars[1], bars[3]):
    l.points[-1] = (l.last-3, *l.points[-1][1:])

# 36: the figure in the middle is only drawn, and the two held
# halves are cut to its outline. Hold both at full width and
# draw the outline on them.
e.drop(36.5+10/384, 7)
left, right = e.long(36.5, 0), e.long(36.25, 8)
left.points = [left.points[0], left.points[-1]]
right.points = right.points[:2] + right.points[-1:]
e.draw(*((36.5+t/384, x) for t, x in (
    (10, 6.7), (14, 4), (18, 5.3), (20, 2.7), (64, 2.7), (66, 6.7), (70, 5.3), (74, 6.7),
    (74, 9.3), (70, 12), (66, 9.3), (64, 13.3), (46, 13.3), (46, 12), (42, 9.3),
    (38, 12), (38, 13.3), (20, 13.3), (18, 9.3), (14, 12), (10, 9.3), (10, 6.7))), color='YEL')

# 40: both holds stay down under the still guides up to the
# flick, then the hands land together on the wide accent.
e.c.crushes = [p for p in e.c.crushes if not e.t(40.5) <= p.tick < e.t(41)]
for x in (4, 9):
    e.cut(40.75, x)
    arm = e.long(40.5, x, end=True)
    arm.kind = 'SLD'
    arm.points.append((e.t(40.75), *arm.points[-1][1:]))
    e.line(40.75, x, 41, 0 if x == 4 else 8)

# 49: the other hand comes down from its lift into the middle
# and stays there. All the flashes are pulses of one shaking
# guide around it.
e.clear(49.26, 49.63, ('FLK',))
e.cut(49.25, 5)
guide, = (g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(49.25))
e.c.longs.append(Long('SLD', path(guide), ex=True))
e.line(49, 11, 49.25, 5)

# 25 and 36: a free hand stays up over the rest.
e.line(25.25, 0, 25.7083, 5)
for x, y in ((0, 3), (8, 11)):
    e.line(36.75, x, 37, y)
    tip = e.c.lines[-1].points
    tip[-1] = (tip[-1][0], y, 2, *tip[-1][3:])

# 11 and 23: hold both releases through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((11+23/24, 0, 0), (11+23/24, 12, None), (23+23/24, 0, None), (23+23/24, 13, 11)):
    e.line(m, x, m+0.125, y)
# 24 and 42-48: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((24+11/24, 0, 0), (42.5, 0, 3), (46.5, 12, 9), (48+11/24, 0, 0)):
    e.line(m, x, m+0.125, y)
# 33: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(33, 8, 33.125, 13)
# 37 and 38: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((37.625, 8, 11), (38.625, 3, 3)):
    e.line(m, x, m+0.125, y)
# 41 and 45: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((41, 0, None), (41, 8, 12), (45, 0, 0), (45, 8, None)):
    e.line(m, x, m+5/24, y)
save(e, 639, 29)
