"""ショウタイム×オーディエンス MASTER"""
from song import *
from draft import glide_points

e = start()
# m37: the superimposed guides spell one question mark on
# the full-width hold. Follow the centre of the hook and dot.
write(e, 37 + 11/24, 1/384,
      [arc(0, 71, 4, 29, 1, -.34, 14) + [(.7, 37), (0, 32), (0, 22)],
       arc(0, 0, .65, 6, 0, 2, 12)], x=8)

# m53.5: the right tap and three traces move in on a single
# straight guide, with no upward flick. m56/57: both hands
# follow short parallel strokes, first left and then right.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(53.5)]
e.clear(53.5, 53.76, keys=(9, 16))
e.glide(3, (53.5, 13), (53 + 7/12, 12), (53.75, 9))
for m, d in ((56.75, -1), (57.25, 1)):
    e.clear(m, m + 1/6 + 1/384)
    for x in (3, 11):
        e.slide((m, x, 2), (m + 1/12, x+d, 2), (m + 1/6, x+2*d, 2), ex=d < 0)

# m72-75.5: gold taps supply the missing heads at the start
# and the fork. At the three unjudged seams the original gold
# attacks stay on the incoming side beside the shared step.
for m, x in ((72, 9), (75.5, 14), (93, 2), (95, 12)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x in ((73, 5), (74, 9), (75, 5)):
    e.place(m, 7, x, 2)

# m50 and 92-95: keep the widening taps over the shrinking
# strip. At m93/95 the full-width gold hit starts a headless
# arc on the free side, clear of the opposite tail.
# m103-104: all the flashing traces are held by the two
# vibrating strips. Keep the double lift on the original ends.
# m108.6875: all three traces lie on the fast straight return.
# Keep its visible beats on one five-key strip. The turning
# point stays hidden and distinct from the other hand's end.
last = e.long(107.75, 12)
tip, *steps = last.points[-5:]
assert tip[0] == e.t(108.6875)
knots = [(tip[0], tip[1])] + [(q[0], x) for q, x in zip(steps, (8, 6, 3, 0))]
last.points[-4:] = glide_points(knots, 5, set())[1:]

# 3: carry the right slide release outwards to the next tap.
e.line(3, 8, 3.25, 11)
# 3 and 78: bring each raised hand back on its next tap after the gap.
for m, x, y in ((3.25, 3, 0), (3.5, 8, 8), (78, 8, 8), (78.25, 4, 3), (78.5, 8, 8), (78.75, 1, 0)):
    e.line(m, x, m+0.25, y)
# 18: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(18+1/6, 11, 18.5, 11)
# 60-63: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((60+5/12, 11, 11), (61+1/6, 11, 12), (62+5/12, 0, 0), (63+1/6, 0, 0)):
    e.line(m, x, m+1/3, y)
# 82 and 83: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((82, 8), (82.5, 1), (83, 8), (83.5, 4)):
    e.line(m, x, m+0.25, x)
# 104: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(104, 0, 8, 104.25, 4)
save(e, 440, 30)
