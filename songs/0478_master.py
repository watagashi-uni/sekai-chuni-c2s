"""フューエル MASTER"""
from song import *
from draft import path, trail
e = start()
# 11 and 15: protect the two pickups after the shaking tips.
e.kind(11.5, 12, 'CHR')
e.kind(15.5, 0, 'CHR')

def follow(arm, guide, stops):
    """Keep each curved edge as the guide approaches its integer relays."""
    pts = path(guide)
    for m, x, w in stops:
        a, u, v, _ = arm.points[-1]
        b = e.t(m)
        base, end = (next(p for p in pts if p[0] == t) for t in (a, b))
        for t, left, width, _ in pts:
            if a < t < b:
                f = (t-a)/(b-a)
                lx = left+(u-base[1])*(1-f)+(x-end[1])*f
                lw = width+(v-base[2])*(1-f)+(w-end[2])*f
                arm.points.append((t, round(lx, 3), round(lw, 3), False))
        arm.points.append((b, x, w, True))


# 28: each hand keeps following the return guide, then
# leaves on its original side. Use the curves themselves.
e.c.crushes.clear()
e.clear(28.5, 28.8, ('FLK',))
for x, y, way in ((0, 5, 'AUL'), (11, 6, 'AUR')):
    arm = e.long(28.5, x, end=True)
    g = next(g for g in e.source.longs if g.kind == 'GUIDE' and
             g.tick == arm.last and round(g.points[0][1]) == x)
    follow(arm, g, [(28.625, y, 5), (28.75, x, 5)])
    arm.air = way

# 36-37: the two gold hits already start the flashing arms.
# Follow the actual expansion from the first hidden point.
# The centre trace is covered. Flick straight out of both
# ends just like the following pair, with no extra head.
e.clear(36.75, 37.1)
e.drop(37, 5)
for l in e.c.longs:
    if l.tick == e.t(36.75):
        x = 1 if l.last == e.t(37) else 8
        l.points[0] = (l.tick, x, 7, True)
        l.ex = True
        if x == 8:
            l.points.append((e.t(37), 8, 2, True))
for i, x in ((8, 1), (12, 0)):
    for a, way in ((x, 'L'), (12-x, 'R')):
        e.add('FLK', 37+i/384, a, 4, flick=way)

# 38 and 42: the outside tap crosses the middle long and
# enters a trace-headed hold. Keep the entire sweep down.
# 44 and 49 use the same entry on shorter strokes.
for m, x, y, w, gap in ((38.125, 11, 0, 5, 1/16),
                         (42.125, 0, 11, 5, 1/16),
                         (44.25, 7, 12, 4, 1/16),
                         (44.5, 5, 0, 4, 1/16),
                         (49, 3, 5, 4, 1/32)):
    e.cut(m, x)
    e.clear(m, m+gap, ('FLK',), keys=(0, 8 if m == 49 else 16))
    arm = e.long(m+gap, y)
    arm.kind = 'SLD'
    arm.ex = m == 44.5
    arm.points.insert(0, (e.t(m), x, w, True))

# 41: the short pairs converge on the middle from the edges.
for m in (41, 41.5):
    for i, x in ((8, 3), (12, 4)):
        e.note(m+i/384, x).flick = 'R'
        e.note(m+i/384, 12-x).flick = 'L'

# 46 and 48: the free hand can lift on all three strikes.
e.air(46.125, 8)
e.air(48.25, 4)

# 51: continue the left arm through three traced turns.
# After its final trace the narrow guide is only a drawing.
e.clear(51, 52)
arm = e.long(51, 0, end=True)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(51):
        follow(arm, g, [(51.25, 7, 5), (51.5, 3, 4), (51.75, 7, 3)])
        e.c.crushes.extend(z for z in trail(g) if z.tick >= e.t(51.75))

# 54: take the new right branch on the right of the first
# ribbon, keeping the original full-width flash underneath.
arm = e.long(54.75, 0)
arm.points[:1] = [(arm.tick, 11, 5, True),
                  (arm.tick+2, *arm.at(arm.tick+2), False)]
arm.ex = True

# 60: both strokes go left out of the two short holds.
for m in (60.375, 60.390625):
    e.note(m, 8).flick = 'L'

# 61: carry the upright lift into the second pickup.
e.line(61.75, 0, 62.1875, 5)
# 62: each guide holds still before a small rightward turn.
for m, x, y, w in ((62.25, 3, 5, 2), (62.5, 9, 12, 3)):
    e.cut(m, x)
    e.clear(m, m+.15, ('FLK',))
    e.slide((m, x, w), (m+7/64, x, w), (m+9/64, y, 3))

# 63: the centre tap is the head of the final flashing arm.
e.cut(63, 5)

# 4, 37 and 49: hold both lifts up to the next chord.
for m, x, y in ((4.75, 0, 0), (4.75, 12, 7), (37.75, 0, 0), (37.75, 8, 11), (49.875, 0, 0),
                (49.875, 8, 12)):
    e.line(m, x, m+0.25, y)
# 26: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(26.75, 0, 27.25, 3)
# 38-42 and 56-60: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((38.625, 0, 0), (42.625, 11, 12), (56.75, 0, 0), (60.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 45: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(45, 9, 45.25, 11)
# 55 and 57: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((55.25, 0, 0), (57.25, 9, 12)):
    e.line(m, x, m+0.25, y)
# 55 and 57: the paired slide releases lead to a single wide hit. Keep
# both hands up to that beat.
e.land_pair(55.75, 0, 9, 56, 0)
e.land_pair(57.75, 0, 9, 58, 0)
save(e, 478, 29)
