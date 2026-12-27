"""テトリス MASTER"""
from song import *
from draft import stroke
e = start()
e.c.lines.clear()

# 12 and 25: the short vertical strokes of the two pixel
# inscriptions become isolated dots if read as horizontal
# lines. Follow their centres in tick order on each hold.
e.c.crushes = [p for p in e.c.crushes if p.tick//384 not in (12, 25)]

def ink(m, *paths):
    for pts in paths:
        e.draw(*((m+tick/384, x) for x, tick in pts), color='BLK')

# 12: grass radical, box and crossed stem.
ink(12, [(2/3, 270), (46/3, 270)],
    [(4, 261), (4, 279)], [(12, 261), (12, 279)],
    [(4, 228), (4, 252), (12, 252), (12, 228), (4, 228)],
    [(4, 240), (12, 240)], [(8, 201), (8, 228)], [(2, 216), (14, 216)])

# 25: upper T, E, T beside the cutout; R, I, S below.
for x in (2, 10):
    ink(25, [(x-4/3, 370), (x+4/3, 370)], [(x, 342), (x, 370)])
ink(25, [(22/3, 370), (14/3, 370), (14/3, 344), (22/3, 344)],
    [(14/3, 358), (22/3, 358)],
    [(2/3, 300), (2/3, 328), (8/3, 328), (10/3, 324),
     (10/3, 317), (8/3, 313), (2/3, 313)],
    [(2, 313), (10/3, 300)], [(6, 328), (26/3, 328)],
    [(22/3, 328), (22/3, 302)], [(6, 302), (26/3, 302)],
    [(14, 328), (12, 328), (34/3, 324), (34/3, 320),
     (14, 310), (14, 306), (40/3, 302), (34/3, 302)])

# 11: the three-panel touch on the narrow left tap can
# brush the wider centre tap 88 ms early.
e.kind(11.5, 5, 'CHR')

# 12, 21 and 25: let the drawing finish before lifting
# through the gap. At 25 the full-field hit already starts
# the strip bearing the lettering; its rightmost stroke
# has neither a played head nor a release.
e.kind(13, 11, 'CHR')
e.line(12.75, 0, 13)
e.line(21, 0, 21.375, 4)
e.cut(25.75, 0)
e.long(25.75, 0).ex = True
e.drop(25+341/384, 14)
# The last letter sits in the dark gap beside the strip.
# Use a light outline there so its sides remain visible.
e.draw(*((25+t/384, x) for x, t in ((40/3, 370), (44/3, 370), (46/3, 366),
                                    (46/3, 348), (44/3, 344), (40/3, 344),
                                    (38/3, 348), (38/3, 366), (40/3, 370))), color='YEL')
e.line(26, 0, 26.25, 4)

# 28-29: lift each hand over the neighbouring curve,
# returning to the first tap on the same side.
for m, x, y in ((28, 5, 12), (28.5, 0, 0), (29, 12, 7)):
    e.line(m, x, m+.25, y)
e.kind(35.3125, 9, 'CHR')

# 36-42: follow each rising pair of accents while the
# opposite hand works its short arc.
for m, x, y in ((36, 11, 9), (36.5, 8, 7), (37, 5, 4), (37.5, 3, 1),
                (40.5, 3, 4), (41, 5, 7), (41.5, 8, 9), (42, 11, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 39 and 43: flick out from the moving tip only on its
# exposed side. Keep the parallel hand's lift at the beat.
for m, x, a, b in ((39, 8, 11, 12), (43, 3, 2, 0)):
    e.place(m+1/64, x, a, 3)
    e.place(m+1/32, 11 if x == 8 else 0, b, 4)

# 43-44: keep the widening stroke on straight edges with
# visible pulses, a brief stop, and the real outward lift.
arm = e.long(43.625, 11)
arm.ex, arm.air = True, 'AUR'
arm.points = [(e.t(43.625+i/32), x, w, True) for i, x, w in (
    (0, 11, 5), (1, 9, 7), (4, 5, 7), (6, 3, 7),
    (7, 3, 7), (9, 5, 7), (12, 9, 7))]

# 44-47: the free hand flicks inwards. Its last trace
# coincides with the sudden widening of the other strip:
# keep the broad step on the beat, with the jump just
# before it. No extra hit underneath the expanded strip.
for m, left in ((44.5, True), (45.5, False), (46.75, True),
                (47, False), (47.25, True)):
    e.note(m+1/64, 8 if left else 3).flick = 'L' if left else 'R'
    arm = e.long(44, 0) if m < 46 else e.long(46.5, 5)
    t = e.t(m+1/32)
    i = next(i for i, q in enumerate(arm.points) if q[0] == t)
    arm.points[i:i+2] = [(t-2, *arm.points[i][1:3], False), (t, *arm.points[i+1][1:3], True)]

# 48: bring the crossing pair inward on the two flashes.
# One hand takes the central trace hold without a second
# press. Both then flick through the outer panels.
e.drop(48.40625, 5)
e.clear(48.38, 48.49, ('FLK',))
e.long(48.125, 0).points.append((e.t(48+25/64), 9, 4, True))
e.long(48.125, 11).points.extend([(e.t(48+25/64), 3, 4, True),
                                  (e.t(48+26/64), 5, 6, True),
                                  (e.t(48.5), 5, 6, True)])
e.place(48+33/64, 3, 2, 3)
e.place(48+33/64, 9, 11, 3)

# 54-55: the guide continues at the left edge in three
# shrinking stages. Stay there while the free hand lifts
# leftward on the uncovered side; finish on the last up.
e.clear(54.75, 55.6)
arm = e.long(54.5, 0)
arm.points.extend([(e.t(55)-2, 0, 8, False), (e.t(55), 0, 5, True),
                   (e.t(55.25)-2, 0, 5, False), (e.t(55.25), 0, 3, True),
                   (e.t(55.5), 0, 3, True)])
arm.air = 'AUL'
# The last two samples contract to the left over 22 ms.
# Keep the release on the beat, tracing the shrinking edge.
e.draw((55.5, 12), (55.5+1/128, 9+1/3), (55.5+1/64, 6+2/3), color='YEL')
for m, x, w in ((54.75, 8, 8), (55, 5, 10), (55.25, 3, 10)):
    e.add('CHR', m, x, w, air='AUL')

# 58-59: the little diamond strokes belong on the three
# strips. Draw each at its actual centre, including the
# diagonals. Keep the quick outgoing flicks outside the
# tips, then lift across the final gap.
e.c.crushes = [p for p in e.c.crushes if p.tick < e.t(58)]
for g in e.source.longs:
    if e.t(58.75) < g.tick < e.t(59.5) and not g.head and not g.end:
        for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
            e.c.crushes.append(stroke(t, x+w/2, u, y+v/2, 'BLK'))
for m, x, y, z in ((59, 3, 2, 0), (59.25, 8, 11, 12)):
    e.place(m+1/64, x, y, 3)
    e.place(m+1/32, 0 if x == 3 else 11, z, 4)
e.line(59.5, 0, 60, 8)

# 26 and 32: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x in ((26.5, 11), (32.5, 12)):
    e.line(m, x, m+0.25, x)
# 33 and 46: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m in (33, 46):
    e.line(m, 0, m+0.25, 0)
# 42: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(42.5, 0, 42.75, 0)
# 53 and 57: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((53, 11, 12), (53.5, 0, 0), (57, 0, 0), (57.5, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 627, 29)
