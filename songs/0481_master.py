"""明鏡止水 MASTER"""
from song import *
e = start()
from draft import trail
e.ground()
e.flow()
# 1: a guide from each half of the chord fades to the edges over the bar.
# Nothing is judged on it: drawn only.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(1): e.c.crushes.extend(trail(g))

# 3, 5 and 7: under the long tones of the right hand the left one touches
# a trace every 0.2 s, two or three cells apart, with no key and no flick
# among them. The finger rests on the glass and walks: one strip a phrase
# with a step on every trace. The right hand's traces have guides that
# stand still: holds, lifted at 8.25 where PJSK has the flick.
for m in (3, 5, 7):
    e.clear(m, m+1.26, ('FLK',))
    for x in (13, 8, 11): e.cut(m+{13: 0, 8: .5, 11: .875}[x], x)
    e.slide(*[(m+i/8, x, 3) for i, x in ((0, 0), (1, 3), (2, 5), (3, 3), (5, 3), (6, 0), (7, 5), (9, 3))], ex=True)
    e.hold(m, m+.25, 13, 3, ex=True)
    e.hold(m+.5, m+.75, 8, 3, ex=True)
    e.hold(m+.875, 8.25 if m == 7 else m+1.75, 11, 3, ex=True, air='AIR' if m == 7 else None)

# 43 and 44: from a tap one hand stays on a guide that breathes in and out
# every 1/16 for a whole bar, a trace on each turn, while the other hand
# plays beside it. No rubbing: one strip in the guide's own shape. The
# first is flicked up at the end.
for m, wide, narrow in ((43, (9, 7), (11, 4)), (44, (0, 7), (1, 4))):
    e.cut(m, wide[0])
    e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+1) and (n.cell > 7) == (m == 43))]
    e.slide(*[(m+i/16, *(narrow if i % 2 else wide)) for i in range(17)], air='AIR' if m == 43 else None)

# 52: the middle is struck again. The left hand has come back from its
# zigzag and goes on to the taps at the left, the right one starts the
# mirrored zigzag with that tap. The first strip ends on the last trace
# before it, on the cells left of the tap, or saving would join the two.
for m in (51, 52): e.drop(m, 5)
steps = (5, 3, 4, 1, 3, 0, 1, 0, 1, 0, 1, 0, 3, 1, 4, 3)
e.slide((51, 5, 6), *[(51+i/16, x, 5) for i, x in enumerate(steps[:-1]) if i], (51.9375, 2, 3))
e.slide((52, 5, 6), *[(52+i/16, 11-x, 5) for i, x in enumerate(steps) if i], (53, 5, 6))

# 8.25: the only flick of the opening, a beat and a half of rest. 25, 29,
# 55 and 59: each section opens with both halves flicked outwards and
# nothing before the next pair a beat later.
e.line(8.25, 11, 8.625, 8)
for m, right in ((25, 12), (29, 11), (55, 12), (59, 8)):
    for x, y in ((0, 0), (8, right)):
        e.line(m, x, m+.25, y)
        t, _, _, h, action = e.c.lines[-1].points[-1]
        e.c.lines[-1].points[-1] = (t, *e.any(m+.25, y)[1:3], h, action)

# 27, 30 and 32: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x in ((27.25, 0), (30.75, 0), (32.25, 12)):
    e.line(m, x, m+0.25, x)
# 27: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(27.75, 12, 28.125, 12)
# 43, 63 and 64: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((43, 0), (63.5, 12), (64.5, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 63: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((44, 9, 12), (63, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 481, 28)
