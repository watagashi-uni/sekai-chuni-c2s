"""君に贈る未来 MASTER"""
from song import *
from draft import glide_points, span, trail
e = start()

# 16: the four right stabs start separately. On the last three
# strike beside the ending strip; keep the narrow held sections.
for m in (16.625, 16.75, 16.875):
    l = e.long(m, 9)
    l.points[0] = (l.tick, 8, 4, True)
    l.ex = True

# 21-22: the little flying layers have no heads or tails.
# The four real alternating hits stay down to their outward swipes.
e.c.longs = [l for l in e.c.longs if not e.t(21.75) <= l.tick < e.t(22.75)]
for g in e.source.longs:
    if e.t(21.75) <= g.tick < e.t(22.75) and not g.head and not g.end:
        e.c.crushes.extend(trail(g))
for i in range(4):
    m, x = 21.75+i/4, i%2*8
    e.cut(m, x)
    e.clear(m+.25, m+.26, ('FLK',))
    e.hold(m, m+.25, x, 8, air='AUR' if x else 'AUL')

# 27-41 and 75: a directional trace and a zero-length hold share
# the whole panel. Take the original lift on that tap, or directly
# off the four real slide tips, never on an extra one-key flick.
for n in e.source.notes:
    m = n.tick/384
    if not n.trace or not n.flick or not (27 <= m < 42 or m == 75):
        continue
    x = span(n.cell, n.width)[0]
    f = e.note(m, x, ('FLK',))
    e.c.notes.remove(f)
    obj = (e.long(m, x, end=True) if m in (31.5, 32.5, 39.5, 40.5)
           else e.note(m, x))
    obj.air = {'L': 'AUL', 'R': 'AUR', 'U': 'AIR'}[n.flick]

# 42: the quick swipe leaves the right tap and runs inward.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(42) < n.tick < e.t(42.125):
        n.flick = 'L'

# 47-50: two alternating paths. Each flat half bar has a trace
# head, reached by the preceding slow movement without a new hit.
# Keep the last quiet convergence, then the six-tick outward split.
e.clear(47, 50.53)
e.c.lines.clear()
e.c.crushes = [c for c in e.c.crushes if not e.t(50) <= c.tick < e.t(51)]
a, b = e.long(43, 0), e.long(47, 13)
b.kind = 'SLD'
e.c.longs = [l for l in e.c.longs if not e.t(47.5) <= l.tick < e.t(50)]
for m, xs, ys in ((47, (0, 1, 3, 5, 8), (11, 13, 13, 13, 12, 11)),
                  (48, (5, 3, 1, 4, 7), (9, 12, 12, 12, 11, 9)),
                  (49, (4, 1, 0, 3, 5), (8, 11, 11, 11, 9, 8))):
    for d, x in zip((2, 4, 6, 7, 8), xs):
        a.points.append((e.t(m+d/16), x, 3, True))
    a.points.append((e.t(m+1), xs[-1], 3, True))
    for d, x in zip((9, 10, 12, 14, 15, 16), ys):
        b.points.append((e.t(m+d/16), x, 3, True))
    if m < 49:
        b.points.append((e.t(m+1.5), ys[-1], 3, True))
# Blend the steps into and out of the stops. Keep the real corners.
for arm in (a, b):
    knots = [(t, x) for t, x, w, v in arm.points if t >= e.t(47)]
    arm.points = [p for p in arm.points if p[0] < e.t(47)] + glide_points(knots, 3, set())
a.points.extend([(e.t(50.5), 6, 2, True), (e.t(50.5)+6, 3, 2, True)])
b.points.extend([(e.t(50.5), 8, 2, True), (e.t(50.5)+6, 11, 2, True)])

# 59-62: the thin flashes are part of the 10000x scroll effect.
# Restore their original timing with unjudged floor trails.
for g in e.source.longs:
    if e.t(59) < g.tick < e.t(62) and not g.head and not g.end:
        e.c.crushes.extend(trail(g))

# 67: the single centre key opens into a pair. Give each hand
# half of the common stem, preserving both curves at the fork.
e.cut(67, 7)
for l in e.c.longs:
    if l.tick == e.t(67):
        left = l.points[-1][1] == 0
        l.points[:2] = [(l.tick, 5 if left else 8, 3, True),
                        (l.tick+192, 4 if left else 8, 4, True)]
        l.ex = True
for m, x in ((70.75, 12), (74.75, 8), (78.75, 12), (90, 11), (90.0625, 0)):
    # Each gold tap is the attack missing from the following strip.
    e.cut(m, x)
    e.long(m, x).ex = True

# 82: follow only the two outer arms through the drawing.
# Both taps feed the paired release. The inner layers are silent.
e.clear(82.5, 83)
for l in list(e.c.longs):
    if e.t(82.5) <= l.tick < e.t(83):
        if not l.air:
            e.c.longs.remove(l)
        else:
            x = 0 if l.points[0][1] == 0 else 8
            l.points.insert(0, (e.t(82.5), x, 8, True))
            l.ex = x == 8
for g in e.source.longs:
    if e.t(82.5) <= g.tick < e.t(82.875) and not g.head and not g.end:
        e.c.crushes.extend(trail(g))

# 83-87: one hand travels across the centre while the other
# marks the small reversals. The seven trace-headed holds are the
# level parts of those same two motions, not fresh attacks.
e.clear(83.5, 87.1)
e.c.longs = [l for l in e.c.longs if not e.t(83.5) <= l.tick < e.t(87)]
e.glide(3,
    (83.5, 1), (83.625, 4), (83.75, 7), (83.875, 9), (84, 12),
    (84.5, 12), (84.625, 9), (84.75, 7), (84.875, 4), (85, 1),
    (85.5, 1), (85.625, 4), (85.75, 7), (85.875, 9), (86, 12),
    (86.0625, 13), (86.5, 13), (86.625, 11), (86.75, 8),
    (86.875, 5), (87, 3), ex=True)
e.glide(2, *[(83.5 + i/8, x) for i, x in (
    (0, 7), (4, 7), (5, 8), (6, 9), (7, 8), (8, 7), (12, 7),
    (13, 5), (14, 4), (15, 5), (16, 7), (20, 7), (21, 8),
    (22, 9), (23, 8), (24, 7), (28, 7))], ex=True, air='AIR')

# 21, 31, 32, 39 and 40: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((21, 8, 11), (31, 11, 11), (32, 0, 0), (39, 0, 0), (40, 11, 11)):
    e.line(m, x, m+0.25, y)
# 28 and 36: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((28, 11), (36, 0)):
    e.line(m, x, m+0.25, x)
# 29, 37 and 68: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((29, 0, 0), (29, 8, None), (37, 0, None), (37, 11, 11), (68, 0, None), (68, 8, 8)):
    e.line(m, x, m+0.25, y)
# 30 and 38: hold both flicks up to the next chord.
for m, x, y in ((30, 0, 0), (30, 11, 11), (38, 0, 0), (38, 8, 11)):
    e.line(m, x, m+0.25, y)
# 31 and 39: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((31.5, 0), (39.5, 11)):
    e.line(m, x, m+0.25, x)
# 32, 40 and 54: alternate the slide releases, starting on the right.
# Leave the offbeats to the opposite hand.
for m, x, y in ((32.5, 11, 11), (40.5, 0, 0), (54.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 43: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(43, 9, 43.5, 11)
save(e, 802, 30)
