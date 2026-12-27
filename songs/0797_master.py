"""ラプラスショコラ MASTER"""
from song import *
from draft import trail
e = start()

# 1: the two gold taps drive a layered ornament. Keep each outside
# arm through the last trace; draw the inner paths without attacks.
for l in list(e.c.longs):
    if l.tick == e.t(1):
        x = l.points[0][1]
        e.cut(1, x)
        l.ex = True
        l.points.append((e.t(1.25), x, 7, True))
    elif e.t(1) < l.tick < e.t(1.25):
        e.c.longs.remove(l)
for g in e.source.longs:
    if e.t(1) < g.tick < e.t(1.25) and g.kind == 'SLD':
        e.c.crushes.extend(trail(g))

# 10-16, 26-31, 33, 38-43 and 48-55: the gold tap under each
# headless strip is its attack. Retain the far-side swipes and taps.
for m, x in ((10, 7), (11, 7), (12, 13), (13, 0), (13.25, 11),
             (15, 7), (16, 0), (16.5, 0), (26.25, 0), (26.75, 11),
             (29-1/24, 8), (30.25, 11), (30.75, 0), (31.25, 8), (34-1/24, 9),
             (38.25, 11), (38.75, 0), (41-1/24, 0), (42.25, 0), (42.75, 11),
             (43.25, 5), (49-1/24, 0), (50.25, 11), (50.75, 0), (51.25, 5),
             (54-1/24, 9), (54+11/24, 0), (55-1/24, 9)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 10, 11 and 15: carry the entering hand back along its own
# half of the fan. The new gold strike starts on the other side.
for m, x in ((10.5, 0), (11.5, 11), (15.5, 0)):
    e.cut(m, 8)
    a = e.long(m, 7, end=True)
    for l in [l for l in e.c.longs if l.tick == e.t(m)]:
        if (l.points[-1][1] == 0) == (x == 0):
            l.points[0] = (l.tick, x, 5, True)
            l.ex = True
        else:
            a.points.extend(l.points[1:])
            e.c.longs.remove(l)

# 12: the incoming right arm already ends on the guide's trace;
# keep the left strike and show its curve without a second tip.
e.drop(12.5, 1)
e.add('CHR', 12.5, 0, 9)
g = next(g for g in e.source.longs if g.tick == e.t(12.5) and g.kind == 'GUIDE')
e.c.crushes.extend(trail(g))

# 13-14: the upward traces are releases of the three real holds.
for m, x in ((13.75, 1), (13.75, 10), (14, 8)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# 29, 41 and 49: follow the ground zigzags through both reversals.
# The left arm in 49 has already entered on the preceding slide.
e.c.lines.clear()
for m, xs in ((29, (0, 5, 1, 7)), (41, (12, 7, 11, 5)),
              (49, (5, 11, 7, 12)), (49, (0, 5, 1, 7))):
    e.cut(m+.125, xs[0])
    e.cut(m+1/3, xs[-1])
    pts = [(e.t(m)+t, x, 4, True) for t, x in zip((48, 80, 96, 128), xs)]
    if m == 49 and xs[0] == 0:
        e.long(m+.125, 1, end=True).points.extend(pts[1:])
    else:
        e.c.longs.append(Long('SLD', pts))

# 32, 44 and 52: one continuous slow gesture changes direction
# several times against the other hand's held curve. Keep each
# pulse on the new constant-width path instead of a mid-run lift.
for m, xs in ((32, (9, 12, 9, 7, 9, 12, 9, 7)),
              (44, (3, 0, 3, 5, 3, 0, 3, 5)),
              (52, (9, 7, 9, 12, 9, 7, 9, 12))):
    e.clear(m+.25, m+.63)
    l = e.long(m+5/24, xs[0])
    l.points = [(e.t(m)+t, x, 4, True) for t, x in zip((80, 96, 128, 144, 192, 208, 224, 240), xs)]
    if m == 52:
        e.long(52.5, 4).points.extend([(e.t(52)+224, 3, 4, True), (e.t(52)+240, 5, 4, True)])

# 37: a single narrowing diagonal across five slowly moving gold
# traces. Match the straight guide with evenly tapering steps.
e.clear(37.5, 37.74)
e.slide((37.5, 7, 9), (37+7/12, 4, 7), (37+2/3, 1, 4),
        (37+17/24, 0, 3), ex=True)

# 46: these five central traces never move. Mark the inner three
# without lifting a finger off the two keys.
e.clear(46, 46.68, keys=(7, 9))
e.slide(*[(46+t/24, 7, 2) for t in (0, 3, 8, 11, 15)], ex=True)

# 54-55: each pair of tips sweeps in parallel to the next side.
# Keep the short swipes but match the actual direction on both.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(54) <= n.tick < e.t(55.4):
        n.flick = 'L' if e.t(54.5) < n.tick < e.t(55) else 'R'

# 31: aim the first swipe through the inner three keys of its
# trace; keep a full two-key movement to the second flick.
n = e.note(31.25 + 8/384, 2)
n.cell, n.width = 2, 3

# 2: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(2.5, 13, 2.875, 11)
# 3: carry the right slide release straight up to the next slide.
e.line(3.5, 11, 3.75, 12)
# 6 and 8: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((6.375, 12, 9), (8.375, 0, 3)):
    e.line(m, x, m+0.25, y)
# 18 and 22: hold both slide releases up to the next chord.
for m, x, y in ((18.5, 1, 0), (18.5, 8, 7), (22.5, 4, 5), (22.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 21: hold both slide releases up to the next chord.
e.line(21.5, 3, 21.75, 1)
e.line(21.5, 11, 21.75, 9)
# 26 and 38: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((26+11/24, 12), (26+23/24, 0), (38+11/24, 0), (38+23/24, 12)):
    e.line(m, x, m+1/6, x)
# 33 and 53: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((33.25, 0, 3), (33.25, 12, None), (53.25, 0, None), (53.25, 12, 11)):
    e.line(m, x, m+5/24, y)

# 25: a widening lift on one side and an inward sweep on the other.
# Each sweep starts from the outside gold hit. Trade hands six times.
for i in range(6):
    e.add('FLK', 25 + i/8 + 1/96, 3 if i%2 else 9, 4, flick='R' if i%2 else 'L')
save(e, 797, 30)
