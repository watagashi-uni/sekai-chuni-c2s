"""Surges MASTER"""
from song import *
e = start()
# Every guide here leaves an ordinary tap: none of them rises.
e.c.lines.clear()

# 1-8: one hand stays on the outer block while its guide flares
# at the three traces. Follow the drawn pulses on the floor.
# 33-38: the same rests are plain strips, so they are HOLDs.
for i in range(8):
    m, x, y = 1+i, 11 if i % 2 else 0, 12 if i % 2 else 1
    e.cut(m, x)
    e.cut(m+.75, x)
    pts = [(m, x, 5)]
    for q in (0, .25, .5):
        pts += [(m+q+1/32, y, 3, False), (m+q+7/32, y, 3, False), (m+q+.25, x, 5)]
    e.slide(*pts)
for i in range(6):
    m, x = 33+i, 12 if i % 2 else 1
    e.cut(m, x)
    e.cut(m+.75, x)
    e.hold(m, m+.75, x, 3)

# 2, 6, 30, 38, 46 and 70: a gold tap leans one lane aside and
# comes back along its guide. One finger, turning on the middle trace.
for m, x, y, w in ((2.625, 5, 4, 3), (6.625, 5, 4, 3), (30.625, 8, 9, 3),
                   (38.625, 4, 3, 3), (46.625, 7, 9, 4), (70.625, 8, 9, 3)):
    for q, k in ((0, x), (1/16, y), (.125, x)):
        e.cut(m+q, k)
    e.slide((m, x, w), (m+1/16, y, w), (m+.125, x, w), ex=True)

# The gold tap and the gold trace 27 ms after it, one lane aside:
# a tap and a brush off it. Each brush goes the way the pair moves.
for t in e.source.notes:
    for a in e.source.notes:
        if t.trace and t.crit and not a.trace and a.crit and t.tick-a.tick == 6 and abs(t.cell-a.cell) < 3:
            n = e.note(t.tick/384, int(t.cell+t.width/2))
            n.kind, n.flick = 'FLK', 'R' if t.cell > a.cell else 'L'

# 29-32: the strips that follow have trace heads, so the finger
# that taps never leaves: it is carried along the guide into them,
# and at 31 over the field and back until the curve ends.
e.cut(29.125, 0)
arm = e.long(29.375, 5)
arm.points[:0] = [(e.t(29.125), 0, 4, True), (e.t(29.1875), 1, 4, True),
                  (e.t(29.25), 3, 4, True), (e.t(29.3125), 4, 4, True)]
e.cut(30.125, 5)
e.cut(30.125+1/64, 3)
e.drop(30.15625, 0)
e.slide((30.125, 5, 4), (30.15625, 0, 4), (30.625, 0, 4))
e.cut(31, 7)
for m in (31, 31.1875, 31.375):
    e.cut(m+1/64, 9)
e.drop(31.03125, 12)
e.drop(31.21875, 7)
arm = e.long(31.40625, 12)
arm.points[:0] = [(e.t(m), x, 4, True) for m, x in (
    (31, 7), (31.03125, 12), (31.1875, 12), (31.21875, 7), (31.375, 7))]

# 43: each tap is drawn over the field along its guide, as the
# single steps at 41 are.
e.clear(43, 43.26, ('FLK',))
e.clear(43.5, 43.76, ('FLK',))
for m, xs in ((43, (7, 9, 12)), (43.125, (5, 3, 0)), (43.5, (12, 9, 7)), (43.625, (0, 3, 5))):
    e.cut(m, xs[0])
    e.slide(*((m+i/16, x, 4) for i, x in enumerate(xs)))

# 53, 55 and 61: a gold tap is the head of its own short hold,
# and the trace at the end is passed by holding it.
for m, x in ((53.25, 8), (53.75, 4), (55.25, 4), (55.75, 8), (61.25, 7), (61.75, 8)):
    e.cut(m, x)
    e.cut(m+1/16, x)
    e.long(m, x).ex = True

# 67-68: the hands wipe across in turn, sixteen steps out and
# back and then two one-way strokes, every trace a step.
e.clear(67, 68.51, ('CHR',))
W = (0, 3, 5, 8, 11)
for m, xs in ((67, (0, 1, 2, 3, 4, 3, 2, 1, 0)), (67.5, (4, 3, 2, 1, 0, 1, 2, 3, 4)),
              (68, (0, 1, 2, 3, 4)), (68.25, (0, 1, 2, 3, 4))):
    e.slide(*((m+i/16, W[k], 6 if k == 2 else 5) for i, k in enumerate(xs)))

# 26: two arms open from one head, half of it for each hand.
for arm in e.c.longs:
    if arm.tick == e.t(26.375):
        arm.points[:1] = [(arm.tick, 4 if arm.at(arm.last)[0] < 4 else 8, 4, True),
                          (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 26, 42 and 44: both hands lift off the crossing at the end of
# the phrase, straight up, and come down on the next two taps.
for m, x, y in ((26.5, 11, 0), (42.5, 12, 3), (44.5, 11, 0)):
    e.line(m, 8, m+.1875)
    e.line(m, 0, m+.25)
    e.kind(m+.1875, x, 'CHR')
    e.kind(m+.25, y, 'CHR')

# 45-48: the outer hand stays up between its two side flicks
# while the other one plays the line alone.
for m, x in ((45.25, 11), (46.25, 0), (47.25, 11), (48.25, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.5, x)

# 9-12: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x in ((9.25, 11), (9.75, 11), (10.25, 11), (11.25, 0), (11.75, 0), (12.25, 0)):
    e.line(m, x, m+0.25, x)
# 19: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(19, 0, 19.25, 0)
# 49: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(49.75, 7, 50, 7)
# 54-62: hold both slide releases through the rest. Only the side with
# a new hit needs to land.
for m, x, y in ((54.5, 0, None), (54.5, 11, 8), (56.5, 0, 4), (56.5, 11, None), (58.5, 0, None),
                (58.5, 11, 12), (62.5, 0, None), (62.5, 11, 11)):
    e.line(m, x, m+0.1875, y)
save(e, 632, 29)
