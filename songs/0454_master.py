"""えれくとりっく・えんじぇぅ MASTER"""
from song import *
from draft import glide_points, trail
e = start()
e.c.lines.clear()

# 3 and 68: the first broad tap is already the head of the
# silent arm. Keep the next two real hits above the moving panel.
for m, x in ((3.25, 4), (68.25, 8)):
    e.cut(m, x)
    # Leave a panel between the real pickup and the
    # opposite release; restore its full body after two ticks.
    arm = e.long(m, x)
    arm.points[:1] = [(arm.tick, 4 if x == 4 else 9, 3, True),
                      (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
# 24: come back from the crossing in the order of the new chord.
e.kind(25, 9, 'CHR')
e.long(25, 4).ex = True
e.line(24.5, 0, 25, 4)
e.line(24.5, 8, 25, 9)
e.kind(25.1875, 3, 'CHR')
e.kind(29.1875, 9, 'CHR')

# 33-34: take each traced return on its own side with the
# corner on the original beat. The direct swipes
# travel away from the other hand. Slide inward
# on the close pair beside the narrow middle taps.
e.clear(33, 35, ('CHR',))
for m, x, y in ((33, 13, 8), (33.25, 5, 0), (34, 8, 13), (34.25, 0, 5)):
    e.slide((m, x, 3), (m+.125, y, 3), (m+.25, x, 3))
for m, x, mid, y in ((33.5, 13, 11, 8), (33.875, 0, 3, 5),
                      (34.625, 0, 3, 5), (34.75, 13, 11, 8),
                      (34.875, 5, 3, 0)):
    e.cut(m, x)
    e.cut(m+.0625, mid)
    e.cut(m+.125, y)
    e.glide(3, (m, x), (m+.0625, mid), (m+.125, y),
            air='AIR' if m == 34.875 else '')

# 34: the inward traces stop beside a genuine strike on
# the other hand. End just inside each original footprint.
for m, x, a in ((34, 5, 5), (34.875, 8, 9)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (arm.last, a, 2, True)

# 35 and 36: one hand follows two triangles while the other
# alternates real taps and ups. Keep the sharp reversal beats.
for m, a, b, air in ((35, 13, 8, 'AIR'), (36, 0, 5, '')):
    e.cut(m, a)
    e.cut(m+1, a)
    e.slide(*((m+i/4, x, 3) for i, x in enumerate((a, b, a, b, a))), air=air)

# 40-41 and 44-45: carry each old slide through its floor
# guide and into the trace-headed arm. The real tap at 44
# leads in; the opposite side lifts off the final trace.
e.clear(40, 41, ('FLK', 'CHR'))
e.clear(44, 45+1/384, ('FLK', 'CHR'))
for m, x, turn in ((40, 12, 7), (40.5, 5, 0), (44, 0, 5), (44.5, 7, 12)):
    if m == 44:
        e.slide((44, 0, 4), (44.25, 5, 4), (44.5, 0, 4))
        arm = e.c.longs[-1]
    else:
        arm = e.long(m, x, end=True)
        arm.points.extend([(e.t(m+.25), turn, 4, True), (e.t(m+.5), x, 4, True)])
    if m == 44.5:
        arm.air = 'AIR'
    else:
        tail = e.long(m+.5, x)
        arm.points.extend(tail.points[1:])
        arm.air = tail.air
        e.c.longs.remove(tail)

# 50 and 52: the raised hand takes the new outer curve.
e.kind(50, 8, 'CHR')
for m in (50, 52):
    e.long(m+.5, 13).ex = True
    e.line(m, 8, m+.5, 13)

# 74-76: no new attacks after the double taper. One hand
# follows each half of the alternating traces. Keep the
# corners sharp, the long approaches smooth and the last
# two unplayed guide curves visible once the hands release.
e.clear(74, 76.01, ('FLK', 'CHR'))
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(74)]
for x, nodes in ((0, ((0, 0), (3, 4), (8, 5), (12, 0), (16, 5),
                      (19, 1), (24, 5), (28, 0), (32, 5))),
                 (13, ((0, 13), (4, 13), (7, 9), (9, 8), (13, 13), (17, 8),
                       (20, 8), (23, 12), (25, 8), (29, 13), (32, 8)))):
    arm = e.long(74, x, end=True)
    knots = [(e.t(74+i/16), a) for i, a in nodes]
    arm.points.extend(glide_points(knots, 3, set())[1:])
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(76):
        e.c.crushes.extend(trail(g))

# 41, 42 and 51: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x, y in ((41, 12, 12), (41.5, 0, 0), (42, 12, 9), (51, 5, 3)):
    e.line(m, x, m+0.25, y)
# 55: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(55.75, 1, 56, 0)
# 61: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(61.625, 0, 61.875, 0)
save(e, 454, 29)
