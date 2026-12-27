"""スロウライト MASTER"""
from song import *
from draft import path
e = start()

# 11 and 63: the finger moves on from the tap over a still guide,
# at the same speed as in 6 and 32. One short slide, to the
# right.
for m in (11.875, 63.875):
    e.cut(m, 0)
    e.clear(m+1/32, m+1/8, ('FLK',))
    e.slide((m, 0, 4), (m+1/16, 3, 4), (m+1/8, 5, 4))

# 20 and 37-55: a wide hit with a flash beside it, 17-26 ms
# later. The hand flicks out of the hit, on the keys that the
# hit leaves free.
for m, x in ((20.375, 5), (20.375, 13)):
    e.add('FLK', m+1/96, x, 3, flick='R')
for m, x, y, w, way in ((37.5, 3, 3, 2, 'L'), (37.75, 12, 13, 3, 'R'), (38.5, 3, 3, 2, 'L'),
                        (38.75, 9, 11, 2, 'R'), (41.5, 9, 11, 2, 'R'), (41.75, 0, 0, 3, 'L'),
                        (42.5, 12, 13, 3, 'R'), (42.75, 0, 0, 3, 'L'), (55.1875, 3, 3, 2, 'L')):
    n = e.note(m+1/64, x)
    n.kind, n.flick, n.cell, n.width = 'FLK', way, y, w

# 21-26: the traces inside the funnels are narrower than the
# strip, and the draft pinches it at each. Draw the strip's own
# outline again, with a visible step where it lies on whole keys.
for m, a, b in ((21, 21.07, 22.7), (23, 23.07, 24.45), (26, 26.07, 26.7)):
    drawn, = (l for l in e.source.longs if l.kind == 'SLD' and l.tick <= e.t(m) < l.last and max(q[2] for q in l.points) > 15)
    arm, = (l for l in e.c.longs if l.kind == 'SLD' and l.tick <= e.t(m) < l.last)
    a, b = e.t(a), e.t(b)
    steps = [t for t, *_, seen in arm.points if seen and a < t < b]
    edge = Long('SLD', path(drawn))
    points = {t: (t, x, w, False) for t, x, w, _ in edge.points if a < t < b}
    for t in steps:
        x, w = edge.at(t)
        left, right = round(x), round(x+w)
        snug = abs(left-x) < .3 and abs(right-x-w) < .3
        points[t] = (t, left, right-left, True) if snug else (t, x, w, False)
    arm.points = sorted([q for q in arm.points if not a < q[0] < b] + list(points.values()))

# 25: the gold tap starts the unjudged fan. Show its full-width
# turn once. The stationary strip beside it carries the traces.
e.cut(25, 9)
fan = e.long(25, 9)
fan.ex = True
fan.points = [(t, x, w, shown or t == e.t(25.0625)) for t, x, w, shown in fan.points]

# 25-27: the free hand swipes up beside the strips.
for m, x in ((25.25, 12), (25.75, 12), (26.25, 0), (26.75, 0), (27.25, 12), (27.75, 0)): e.air(m, x)

# 28: the left hand stays down after the strip, swings out to
# the edge and flicks back to the right.
e.clear(28.55, 28.76, ('FLK',))
arm = e.long(28.375, 0)
guide, = (g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(28.5))
arm.points += [(t, x, w, False) for t, x, w, _ in path(guide) if t > arm.last]
arm.points = [(e.t(28.625), 0, 5, True) if t == e.t(28.625) else (t, x, w, v) for t, x, w, v in arm.points]
arm.points[-1] = (e.t(28.75), 4, 9, True)
arm.air = 'AUR'

# 31: two strips lie on each other until the middle of the
# sweep, then they part. The right hand takes the first. The left
# one is up from its flick and joins where they part.
e.cut(31.9375, 9)
b, = (l for l in e.c.longs if l.tick >= e.t(31.93) and l.last == e.t(32.375))
t = e.t(32.125)
b.points = [(t, 5, 4, True), (t+2, *b.at(t+2), False)] + [p for p in b.points if p[0] > t+2]
b.ex = True

# 49-51: a strip from side to side, with a full-width hit on
# every swing. The other hand has the taps, so the hands change
# places in each hit. The old strip lets go on its last keys and
# the new head takes the rest of the hit.
def parts(arm, *cuts):
    """Cut a long at each (measure, tail, head) into one for each hand."""
    e.c.longs.remove(arm)
    points, new = arm.points, []
    for m, tail, head in cuts:
        t = e.t(m)
        at = arm.at(t+2)
        new.append(points_until(points, t) + [(t, *tail, True)])
        points = [(t, *head, True), (t+2, *at, False)] + [p for p in points if p[0] > t+2]
    new.append(points)
    out = [Long(arm.kind, p, ex=i > 0 or arm.ex) for i, p in enumerate(new)]
    out[-1].air = arm.air
    e.c.longs += out
    return out


def points_until(points, t): return [p for p in points if p[0] < t]


for m in (49.5, 49.875, 50.375): e.cut(m, 0)
parts(e.long(49, 8), (49.5, (12, 4), (0, 12)), (49.875, (0, 4), (4, 12)), (50.375, (12, 4), (0, 12)))

# 59-60: the strip swings through the middle and the taps swing
# against it. In the middle one hand goes up from the strip and
# the other one takes it over, a half of the head each.
e.clear(59.49, 60.51, ('FLK',))
a, b, c = parts(e.long(59, 4), (59.5, (8, 4), (4, 4)), (60, (4, 4), (8, 4)))
a.air = b.air = 'AIR'

# 60: the two arms part again. The hand on the strip goes on to
# the right, the other one comes in for the left arm.
right = e.long(60.5, 4)
e.c.longs.remove(right)
t = e.t(60.5)
left = Long('SLD', [(t, 4, 4, True), (t+2, *c.at(t+2), False)] + [p for p in c.points if p[0] > t+2], ex=True, air='AIR')
c.points = [p for p in c.points if p[0] < t] + [(t, 8, 4, True)] + [p for p in right.points if p[0] > t]
c.air = 'AIR'
e.c.longs.append(left)

# 35, 49 and 60: hands that stay up over a rest. A line ends
# no wider than the key that it comes down on.
for m, x, m2, y in ((35.9375, 0, 36.125, 0), (35.9375, 9, 36.125, 11), (49, 0, 49.25, 3),
                    (60.75, 0, 61, 0), (60.75, 12, 61, 9)):
    e.line(m, x, m2, y)
    tip, (t, cell, w) = e.c.lines[-1].points, e.any(m2, y)[:3]
    if tip[-1][1] < cell or sum(tip[-1][1:3]) > cell + w: tip[-1] = (t, cell, w, *tip[-1][3:])

# 2 and 3: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((2.9375, 12), (3.4375, 1)):
    e.line(m, x, m+0.1875, x)
# 5: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(5.875, 8, 6.125, 12)
# 37 and 41: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((37, 0, None), (37, 9, 9), (41, 0, 1), (41, 9, None)):
    e.line(m, x, m+0.1875, y)
# 39 and 43: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((39, 9, 9), (43, 0, 1)):
    e.line(m, x, m+0.25, y)
# 53 and 57: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((53.5, 7), (57.5, 4)):
    e.line(m, x, m+0.1875, x)
# 54: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(54.75, 9, 55, 9)
# 55: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(55.5, 9, 55.75, 9)
# 56: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(56, 1, 56.1875, 0)
save(e, 826, 29)
