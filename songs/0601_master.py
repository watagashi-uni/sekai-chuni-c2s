"""ルマ MASTER"""
from song import *
from draft import stroke
e = start()

# 0, 79: one centre strike feeds both sides. Split the shared cap between
# the hands, then resume both original eased paths to the two separate lifts.
for m in (.25, 79.25):
    for l in e.c.longs:
        if l.tick == e.t(m):
            t, x, w, _ = l.points[0]
            l.points[0] = (t, 5 if l.points[-1][1] == 0 else 8, 3, True)

# 4-6, 20, 40-44, 72, 77: keep the repeated strike just 97 ms after
# a moving tip, but protect it from the fingers finishing that movement.
for m in (4.75, 6.75, 20.75, 40.6875, 44.6875, 72.6875, 77.75):
    e.kind(m, 6, 'CHR')

# 16: the left hand plays three traces along the guide before lifting.
# Keep it on the keys until the actual up flick, opposite the right taps.
e.c.lines.clear()
e.cut(16, 5)
e.cut(16.25, 1)
e.glide(4, (16, 5), (16.125, 3), (16.25, 0), air='AIR')

# 27.5: both hands fan out from the real centre tap. The two outer heads
# are contact traces only 49 ms later, so stop there without reattacking.
e.clear(27.5, 27.53125)
for x, k in ((5, 1), (8, 12)):
    l = e.long(27.53125, k)
    l.kind = 'SLD'
    l.points.insert(0, (e.t(27.5), x, 3, True))

# 29.5: reverse that motion from a fresh left tap and the moving right
# tip. Meet in the middle and keep the eased split and both side flicks.
e.clear(29.5, 29.53125)
right = e.long(29.5, 13, end=True)
for l in list(e.c.longs):
    if l.tick != e.t(29.53125): continue
    if l.points[-1][1] == 0:
        l.points.insert(0, (e.t(29.5), 0, 5, True))
    else:
        right.points.extend(l.points)
        right.air = l.air
        e.c.longs.remove(l)

# 30, 34: the tiny headless flashes appear during the speed jumps. Trace
# each stroke in gold without adding an aerial plate or a ground attack.
for g in e.source.longs:
    if g.tick // 384 not in (30, 34) or g.head or g.end: continue
    for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
        if g.kind == 'HLD' or (x, w) == (y, v) and t < u:
            e.c.crushes.append(stroke(t, x + .25, u, x + w - .25, 'YEL'))
        elif (x, w) != (y, v):
            for edge in (.125, .875):
                e.c.crushes.append(stroke(t, x + w*edge, u, y + v*edge, 'YEL'))

# 31, 35: the critical side flick already starts the headless curve.
# Strike once, following it out to the edge before lifting that hand.
for m, way in ((31.375, 'AUR'), (35.375, 'AUL')):
    e.cut(m, 7)
    l = e.long(m, 7)
    l.ex, l.air = True, way

# 36-38 and 59: carry the up flicks through the rests to the next
# attacks. At 59 both ribbons converge, with just one actual lift.
e.kind(36, 8, 'CHR')
e.line(36, 8, 36.875, 7)
e.long(38, 9).ex = True
e.line(37.375, 3, 38, 3)
e.line(37.375, 12, 38, 9)
e.line(59, 8, 59.5, 2)

# 45, 47: five pairs of lifts and a centre double. Each hand can bounce
# at 195 ms spacing, with no strip under it until the next pair at 45.625.
for j in range(4):
    for k in (2, 12): e.air(45 + j/8, k)
e.air(47.125, 7)

# 49-53: leave the fast outward traces as flicks. At 51 and 53 lift on
# the same outward stroke as the original side flick, before changing hands.
e.long(51.125, 7, end=True).air = 'AUL'
for m in (53.125, 53.875): e.air(m, 7, 'AUR')

# 56-57: each two traces only 12 ms apart can be caught on one key.
# One gold beat per pair lets the opposite hand follow its long curve.
for m, x in ((56, 11), (57, 2)):
    e.clear(m, m + 1, ('FLK',))
    for j in range(4): e.add('CHR', m + .125 + j/4, x, 3)

# 62-63: alternate the three lifts, then let each released hand sweep
# inwards off its short hold. The other hand stays on the next hold.
for m in (62.625, 62.75): e.long(m, 7, end=True).air = 'AIR'
for n in e.c.notes:
    if e.t(63) < n.tick < e.t(63.5) and n.kind == 'FLK':
        n.flick = 'RL'[(n.tick // 48) % 2]

# 64, 68: one hand taps the counter-rhythm while the other has 195 ms
# between successive side flicks, starting from the end of its curve.
for m, k, way in ((64, 12, 'AUR'), (68, 2, 'AUL')):
    e.long(m + .625, k, end=True).air = way
    e.air(m + .75, k, way)
e.air(68.875, 5, 'AUL')

# 73.875-74.5: each stop after the first is a trace head. Slide both
# hands together, keep the flat stops and sharp returns as visible steps
# and lift right on the last release, never halfway through an active hold.
e.clear(74, 74.5)
stops = sorted((l for l in e.c.longs if e.t(73.875) <= l.tick < e.t(74.5)),
               key=lambda l: l.points[0])
for side in (0, 1):
    points = []
    for l in stops[side::2]:
        points.extend(l.points)
        e.c.longs.remove(l)
    e.c.longs.append(Long('SLD', points, ex=bool(side), air='AUR'))

# 11, 15, 23, 27 and 60: keep both hands up from the lifts to the next
# pair of hits.
for m, x, y in ((11.75, 3, 5), (11.75, 11, 12), (15.75, 0, 5), (15.75, 11, 11), (23.75, 3, 0),
                (23.75, 11, 12), (27.75, 0, 0), (27.75, 11, 11), (60.25, 0, 3), (60.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 18: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(18, 8, 18.25, 12)
# 32: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(32.25, 11, 32.5, 11)
# 37: hold both flicks up to the next chord.
e.line(37.1875, 1, 37.375, 0)
e.line(37.1875, 8, 37.375, 8)
# 54 and 55: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((54, 0), (55, 11)):
    e.line(m, x, m+0.1875, x)
save(e, 601, 30)
