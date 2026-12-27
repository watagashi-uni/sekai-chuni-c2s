"""くうになる MASTER"""
from song import *
from draft import trail
e = start()
# 31, 40 and 44: each double up shifts to the following
# chord. Keep the left and right strokes in their own order.
for m, a, b, x in ((31, 5, 12, 0), (31.5, 0, 7, 5),
                   (40.75, 5, 12, 5), (44.75, 5, 12, 0)):
    if m == 31:
        e.kind(m, a, 'CHR')
        e.long(m+.25, x).ex = True
    if m == 31.5:
        e.kind(m, b, 'CHR')
    if m == 40.75:
        e.long(m+.25, 12).ex = True
    e.line(m, a, m+.25, x)
    e.line(m, b, m+.25, 7 if m == 31 else 12)

# 45-48: both traces travel inward from the edge tap.
# They fit a single stroke, away from the next outside tap.
for bar in (45, 46, 47, 48):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(bar) <= n.tick < e.t(bar+1):
            n.flick = 'L' if bar%2 else 'R'

# 53: both raised hands meet the next chord.
e.kind(53.5, 4, 'CHR')
e.kind(53.5, 8, 'CHR')
e.line(53.5, 4, 53.75, 5)
e.line(53.5, 8, 53.75, 12)

# 57: the left attack and left trace bookend the broad panel.
# Stay on that side and release outward with the right slide.
# The four crosses are each printed three times in the guide;
# draw each distinct stroke once with no extra judgement.
e.cut(57, 0)
e.cut(57.5, 0)
e.hold(57, 57.5, 0, 8, air='AUL')
seen = set()
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(57) < g.tick < e.t(57.5):
        key = tuple(g.points)
        if key not in seen:
            e.c.crushes.extend(trail(g, color='BLK'))
            seen.add(key)

# 22 and 24: alternate the flicks over the rests, starting on the
# right.
for m, x in ((22.5, 12), (24.5, 0)):
    e.line(m, x, m+0.25, x)
# 25: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(25.5, 0, 25.875, 0)
# 57: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(57.75, 12, 58, 12)
# 65: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(65, 12, 65.25, 11)
# 66: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(66, 0, 66.25, 0)
save(e, 417, 29)
