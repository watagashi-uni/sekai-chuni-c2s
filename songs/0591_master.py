"""吉原ラメント 再来盤 MASTER"""
from song import *
from draft import trail
e = start()

# 13-20: retain all the separate short holds. Each of the
# three centre accents sweeps onto a new trace after 20 ms.
for m, x, way in ((14.75, 1, 'L'), (16.75, 9, 'R'), (18.75, 1, 'L')):
    n = e.note(m+1/64, x)
    n.kind, n.flick = 'FLK', way

# 29-36: carry the paired lifts to the next outside hits.
for m, x, y, a, b in ((29, 5, 8, 3, 8), (31, 8, 5, 11, 5), (33, 5, 8, 3, 8)):
    e.kind(m+.25, y, 'CHR')
    e.line(m+.25, x, m+.5, a)
    e.line(m+.25, y, m+2/3, b)
for x, y in ((0, 1), (12, 8)):
    e.line(36.25, x, 36.5, y)

# 37 and 74: both strokes in each quick pair travel the
# same way. The second one starts on the outside.
for m in (37, 37.5, 74, 74.5):
    e.note(m+13/48, 8).flick = 'L' if m < 40 else 'R'

# 44 and 81: the free hand lifts while the outside arm
# continues. Retain all the drawn ornaments in the gaps.
for m, x, y in ((44, 4, 12), (81, 0, 0)):
    e.kind(m+5/12, x, 'CHR')
    e.line(m+5/12, x, m+.75, y)

# 55: the held hand covers the centre of the full-width
# trace head. Enter its left branch on the exposed side,
# then keep the full opening and both narrowing arms.
arm = e.long(55, 0)
arm.points[:1] = [(arm.tick, 0, 6, True), (arm.tick+2, *arm.at(arm.tick+2), False)]

# 65-66: the outer hand stays at the end of its wave,
# following the taper to the stationary pulse.
for m, x, y in ((65, 7, 13), (66, 12, 0)):
    arm = e.long(m, x)
    e.cut(m+.75, y)
    arm.points.append((e.t(m+.75), y, 3, True))
e.c.crushes = [p for p in e.c.crushes if not e.t(65.5) <= p.tick < e.t(66.75)]

# 69-70: let the right hand stay up during the left arcs.
e.kind(69, 12, 'CHR')
e.line(69, 12, 69.5, 12)
e.kind(70, 7, 'CHR')
e.long(70.5, 9).ex = True
e.line(70, 7, 70.5, 9)

# 86-89: the three shrinking flashes share a position.
# Keep the drawings and press once until the last trace.
for m, x in ((86, 0), (87, 4), (88, 8), (89, 12)):
    e.cut(m+.5, x)
    arm = e.long(m, x)
    arm.kind, arm.ex = 'SLD', True
    arm.points.append((e.t(m+.5), x, 4, True))

# 104: the last tap trails off without another judgement.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(104+11/12):
        e.c.crushes.extend(trail(g))

# 20: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(20.25, 4, 20+7/12, 4)
# 42 and 79: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((42+5/12, 4, None), (42+5/12, 8, 8), (79+5/12, 4, 4), (79+5/12, 8, None)):
    e.line(m, x, m+0.25, y)
# 45: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(45.75, 7, 46, 11)
# 49 and 50: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((49.75, 11), (50.75, 0)):
    e.line(m, x, m+0.25, x)
# 72: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(72, 11, 72.5, 8)
save(e, 591, 29)
