"""ドリーマーズビート MASTER"""
from song import *
e = start()
# 6: both hands flick up four times. The draft thinned out the third.
e.air(6.875, 4, 'AUL')
e.air(6.875, 10, 'AUR')

# 8: seven shaken sixteenths, struck by the two hands in turn. Their
# keys overlap, so the draft joined five of them into one slide. In
# the last 1/96 each tail leaves the keys that are struck next.
for m, x, cell, w in ((8.0625, 9, 8, 4), (8.125, 5, 3, 2), (8.1875, 8, 8, 3), (8.3125, 5, 3, 4)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, cell, w, True)

# 12: the crossing hand leaves its slide just before the other one.
e.long(12.375, 1, end=True).air = 'AIR'

# 13 and 15: two wide side flicks lie on both slides, which move that
# way already. They are steps of the slides.
for m, a, b, xs in ((12.75, 1, 13, ((13, 0, 7, 7, 7), (13.5, 2, 7, 5, 7))),
                    (14.75, 13, 1, ((15, 9, 7, 2, 7), (15.5, 7, 7, 4, 7)))):
    for l, i in ((e.long(m, a), 1), (e.long(m+.125, b), 3)):
        for s in xs:
            t = e.t(s[0])
            l.points = sorted([p for p in l.points if p[0] != t] + [(t, *s[i:i+2], True)])
    for s in xs: e.cut(s[0], 8)

# 14 and 16: one hand holds the swelling slide, the other one swipes
# out of its tail and once or twice more. Each second half of a swipe
# keeps only the keys that the first has not brushed. Both go up.
for m, x, cell, w in ((14+1/96, 12, 11, 2), (14.25+1/96, 14, 12, 3),
                      (16+1/96, 3, 3, 2), (16.25+1/96, 2, 1, 3), (16.5+1/96, 1, 0, 4)):
    e.place(m, x, cell, w)
e.air(14.5, 12)
e.air(16.75, 2)

# 20-26, 28, 50 and 52: a tap runs along a guide, over a trace, into a
# slide with a trace for a head. The finger never leaves: one slide.
def join(m, x, m2, y):
    n, arm = e.note(m, x), e.long(m2, y)
    e.cut(m, x)
    arm.kind, arm.ex = 'SLD', n.kind == 'CHR'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
for m, x, y in ((20.5, 1, 4), (20.75, 14, 12), (22.5, 14, 12), (22.75, 1, 4)):
    e.cut(m+1/64, y)
    join(m, x, m+1/32, 8)
for m, x in ((24.5, 1), (24.75, 14), (26.5, 14), (26.75, 1), (28.5, 1), (28.75, 14)):
    join(m, x, m+1/64, 8)
# The other hand flicks at the same time and brushes the far keys on
# its way out, beside the slide. At 28 those traces are gold.
for m, x, cell, w, way in ((24.5, 14, 11, 5, 'R'), (24.75, 1, 0, 5, 'L'), (26.5, 1, 0, 5, 'L'), (26.75, 14, 11, 5, 'R'),
                           (28.5, 14, 12, 4, 'R'), (28.75, 1, 0, 4, 'L')):
    n = e.note(m+1/32, x)
    n.kind, n.cell, n.width, n.flick = 'FLK', cell, w, way

# 28: five traces on the same two keys and a flick up at the last: a
# short hold.
e.clear(28.1, 28.3)
e.hold(28.125, 28.25, 7, 2, ex=True, air='AIR')

# 34 and 36: gold taps pull a guide over gold traces, a sixteenth
# each. The hand slides through them on the floor.
e.c.lines.clear()
e.clear(34.24, 34.38, keys=(0, 10))
e.slide((34.25, 0, 4), (34.3125, 3, 4), (34.375, 5, 4), ex=True)
e.cut(36.25, 12)
e.cut(36.5, 1)
e.slide((36.25, 11, 4), (36.3125, 8, 4), (36.375, 5, 4), (36.4375, 3, 4), (36.5, 0, 4), ex=True)

# 37: the flicks at the bar lie on the heads of two long notes. A hand
# that has to stay cannot go up; it does at their end.
for x in (1, 14):
    e.cut(37, x)
    e.long(37, x).ex = True

# 41 and 42: the free hand strikes the full-width head while the
# other one still ends its slide at the edge. It takes the rest.
for m, x, cell in ((41.25, 9, 4), (42.25, 5, 0)):
    arm = e.long(m, x)
    arm.points[:1] = [(arm.tick, cell, 12, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 42: both hands sweep from the edges into the middle in 37 ms.
e.clear(42.505, 42.53, kinds=('FLK',))
e.add('FLK', 42.5+1/48, 5, 3, flick='R')
e.add('FLK', 42.5+1/48, 8, 3, flick='L')

# 44, 46 and 48: the wide flick is where the raised hand comes down on
# the second slide. Head and step take it.
for m, x, cell in ((44.5, 1, 7), (46.5, 14, 4), (48.5, 1, 7)):
    e.cut(m, 8)
    other = e.long(m-.5, 15-x)
    other.points = sorted([p for p in other.points if p[0] != e.t(m)] + [(e.t(m), cell, 5, True)])

# 50: both hands spread out of the tails, two traces a hand in 37 ms.
# One brush beside each tail.
for x in (2, 13): e.cut(50.25+1/96, x)

# 50 and 52: the same slide out of a tap in gold. Where it ends, two
# guides open from its last panel into two more trace heads. The hand
# on it goes on to one side. The other hand strikes its own half.
for m, x, y, stay, new, cell in ((50.5, 1, 4, 1, 14, 8), (52.5, 14, 12, 14, 1, 4)):
    e.cut(m+1/64, y)
    join(m, x, m+1/32, 8)
    for k in (4, 11): e.cut(m+.25+1/64, k)
    arm, a, b = e.long(m, x), e.long(m+.25+1/32, stay), e.long(m+.25+1/32, new)
    e.c.longs.remove(a)
    arm.points += a.points
    b.points.insert(0, (e.t(m+.25), cell, 4, True))
    b.ex = True

# 28: up from the shaken hold until the slide. 36: one hand waits in
# the air while the other sweeps under it.
e.line(28.25, 7, 28.5, 9)
e.kind(36.25, 1, 'CHR')
e.line(36.25, 1, 36.5)
# 44-48: a hand is up from each flick to its next key.
e.line(44, 1, 44.5, 5)
e.line(46, 14, 46.5, 9)
e.line(48, 1, 48.5, 5)
for m, x, y in ((45.25, 3, 11), (47.25, 6, 9)):
    e.line(m-.25, 1, m)
    e.line(m-.25, 14, m)
    for k in (x, y): e.kind(m, k, 'CHR')

# 12: carry the left hold release outwards to the next slide.
e.line(12.4375, 4, 12.75, 0)
# 19: sustain the central flick over the rest and land on the tap.
e.line(19, 5, 19.25, 0)
# 21 and 27: the paired lifts lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(21, 0, 9, 21.25, 0)
e.land_pair(27, 0, 9, 27.25, 0)
# 33: open out from the paired slide releases to the next chord.
e.line(33.25, 0, 33.5, 0)
e.line(33.25, 8, 33.5, 12)
# 41: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.land_pair(41.5, 0, 12, 41.75, 4)
save(e, 743, 29)
