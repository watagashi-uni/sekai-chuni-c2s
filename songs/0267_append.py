"""仮死化 APPEND"""
from song import *
from draft import path
e = start()
# 9-11, 22, 24, 32, 34, 40, 75-83: taps overlap the turns or the
# straight part of a strip. Keep their full widths and the taps on top.
# 12.25-13: traces alternate between 13-16 and 11-13. The right hand
# rubs back and forth while the left lifts. Point every return inwards.
for k in range(6):
    e.note(12.3125 + k / 8, 11, ('FLK',)).flick = 'L'
# 16.5: the middle critical tap feeds the narrowing sweep to the right.
e.long(16.5, 7).ex = True
# 24.5, 90.5: a pair of plain taps follows parallel zigzags on the
# floor, lifting only on the wide trace at the end. Keep both fingers
# on the guides and let the free hand take the other side.
assert len(e.c.lines) == 4
e.c.lines.clear()
for g in load_pjsk(sys.argv[1]).longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(24.5), e.t(90.5)):
        pts = path(g)
        e.cut(g.tick / 384, pts[0][1])
        e.c.longs.append(Long('SLD', pts, air='AIR'))
e.cut(25, 1)
e.cut(91, 12)
# 67, 69, 71, 75, 77, 79: two critical taps flick the same way over
# a headless strip starting one tick later. The hand on the destination
# side takes the yellow head, the other flicks. Keep the step into the
# full strip and the original bend rather than requiring a third press.
for m in (67, 69, 71, 75, 77, 79):
    a = 8 if m in (69, 77) else 0
    l = e.long(m, 7)
    e.cut(m, a)
    t, x, w, _ = l.points[0]
    l.points[:1] = [(t, a, 8, True), (t + 2, x, w, False)]
    l.ex = True
    if m < 75:
        # The tail flicks in the direction of a new headless branch
        # one tick later. Slide straight on while the opposite tap lifts.
        r = e.long(m + .875, a + 1)
        assert l.points[-1][1:3] == r.points[0][1:3]
        l.points.extend(r.points[1:])
        l.air = r.air
        e.c.longs.remove(r)
    else:
        # The slide continues through the full-width flick. Give
        # the free hand its half of the accent beside the step.
        n = e.note(m + .875, 8)
        n.cell, n.width = 8 - a, 8
# 82.953125: four wide flicked traces run across the two held
# strips. Sweep to the right as they release, without a third hold.
e.swipe(83 - 3/64, 1, 'R')

# 33 and 86-96: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((33, 8, 12), (86.5, 8, 11), (88.5, 3, 0), (92.5, 0, 3), (94.5, 11, 8), (96.5, 0, 3)):
    e.line(m, x, m+0.25, y)
save(e, 267, 28)
