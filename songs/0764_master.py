"""オツキミリサイタル MASTER"""
from song import *
from draft import stroke
e = start()
# 1-2 and 5-6: two broken lines run up the middle of the wide
# strip and close into a chain of links. The pieces have no
# judgement. Draw them on the strip as they are, without the
# one-tick stubs at their ends.
for g in e.source.longs:
    if g.kind == 'GUIDE' or g.head or g.end or g.last-g.tick > 24:
        continue
    pts = [p for i, p in enumerate(g.points) if i in (0, len(g.points)-1) or
           p[0] not in (g.tick+1, g.last-1)]
    for (t, x, w, _), (u, y, v, _) in zip(pts, pts[1:]):
        e.c.crushes.append(stroke(t, x+w/2, u, y+v/2, 'BLK'))

# 1, 3 and 5: the flicked hand has half a bar to itself while
# the partner holds the strip or takes the single tap.
e.line(1.25, 0, 1.75, 3)
e.line(3.25, 0, 3.875, 4)
e.line(5.25, 11, 5.75, 10)

# 8-9: a plain strike with three slow traces along the guide,
# down to a curve whose head is a trace as well. The hand
# stays on the floor: one stroke from 8.75 to the lift at
# 9.25, a step on every trace.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(8.75)]
e.cut(8.75, 5)
arm = e.long(9, 0)
arm.points[:0] = [(e.t(8.75), 5, 4, True), (e.t(8.8125), 4, 4, True),
                  (e.t(8.875), 3, 4, True), (e.t(8.9375), 1, 4, True)]
arm.ex = True

# 14-15: the raised left hand clears the field for the strip
# that sweeps all the way under it and back.
e.line(14.875, 0, 15.375)

# 15: the strip leaves its tail on a gold guide with three
# traces and keeps going right at the same pace. Follow it.
e.c.crushes = [p for p in e.c.crushes if not e.t(15.75) <= p.tick < e.t(16)]
e.clear(15.76, 15.9)
arm = e.long(14.875, 8)
arm.points.extend((e.t(m), x, w, True) for m, x, w in (
    (15+19/24, 7, 6), (15+5/6, 9, 6), (15.875, 12, 4)))

# 32-76: the traces 1/32 off a strike are one flash of the
# hand, gold or not. Swipe the way each guide goes, also where
# it crosses to the other half of the field.
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 48 or g.tick < e.t(32):
        continue
    for n in e.source.notes:
        if n.trace and g.tick < n.tick <= g.last and abs(g.at(n.tick)[0]-n.cell) <= 1.4:
            for o in e.c.notes:
                if o.tick == n.tick and o.kind != 'TAP' and abs(o.cell+o.width/2-n.cell-n.width/2) <= 1:
                    o.kind, o.flick = 'FLK', 'R' if g.points[-1][1] > g.points[0][1] else 'L'

# 51, 77 and 82: two arms open from one strike in the middle.
# Each hand has its half of it.
e.cut(77, 5)
e.cut(82, 5)
for arm in e.c.longs:
    if arm.tick in (e.t(51), e.t(77), e.t(82)):
        left = arm.points[-1][1] < 5
        arm.points[:1] = [(arm.tick, 5 if left else 8, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 59: the left hand stays up over the shaking strip.
e.line(59.25, 0, 59.75, 5)

# 62: the partner takes the strip at the seam, so the right
# hand can lift off its tail before the wide flick as well.
e.long(62.5, 11).air = 'AUR'

# 67: the last full-width lift is followed by a rest. Both
# hands stay up for it.
e.split(67.875, 0)
e.line(67.875, 0, 68.25, 0)
e.line(67.875, 8, 68.25, 5)

# 77: lift off the tail while the ball swells on the right.
e.line(77.875, 0, 78.25, 0)

# 79: a plain strike held on its guide to the trace, then led
# to the middle, where both hands meet on 80.
e.cut(79.5, 12)
e.cut(79.875, 12)
e.slide((79.5, 12, 4), (79.875, 12, 4), (80, 7, 2))

# 81: the traces one tick after both strikes only carry the
# flick up. Lift off the strikes themselves.
e.clear(81+1/384, 81+2/384)
for x in (0, 8):
    e.air(81, x)

# 9 and 13: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((9.875, 12, 9), (13.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 10, 39 and 40: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((10.875, 9, 12), (39, 11, 11), (40, 0, 0)):
    e.line(m, x, m+0.25, y)
# 14 and 41: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((14.25, 11, 12), (41.5, 11, 9)):
    e.line(m, x, m+0.25, y)
# 18-22: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((18.75, 9, 12), (20.375, 3, 4), (21.375, 3, 3), (22.375, 8, 8)):
    e.line(m, x, m+0.25, y)
# 35 and 37: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x, y in ((35.375, 12, 8), (37.5, 12, 11)):
    e.line(m, x, m+0.25, y)
# 57: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(57, 0, 57.25, 0)
# 85, 86 and 89: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((85.875, 0, 3), (86.875, 3, 0), (89.875, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 764, 29)
