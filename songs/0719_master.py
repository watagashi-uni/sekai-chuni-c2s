"""SHIAWASE FOR YOU! MASTER"""
from song import *
e = start()
# 16-17, 24-25: there is a real tap at each exchange. Keep both
# complete curves and put the attack on the free side of the step,
# ready to sweep out at 24.5, 25 and 25.5.
for m, x in ((16.5, 4), (17, 9), (17.5, 4)):
    e.place(m, 7, x, 3)
for m, x in ((24.5, 10), (25, 4), (25.5, 10)):
    e.place(m, 7, x, 2)

# 28-34: fifteen half-width traces land exactly on the short tails.
# All are already covered. The other hand still taps or flicks out.
for l in e.c.longs:
    if e.t(28) <= l.tick < e.t(35):
        e.cut(l.last/384, l.points[-1][1])
for m, key, landing, other in (
        (28, 13, 28.375, 8), (28.5, 8, 28.875, 10), (29.5, 13, 29.75, 13),
        (30, 1, 30.25, 1), (30.5, 6, 30.875, 4), (32, 6, 32.375, 9),
        (32.5, 9, 32.875, 10), (33.5, 12, 33.75, 12),
        (34, 6, 34.375, 1), (34.5, 4, 34.75, 1)):
    e.kind(m, key, 'CHR')
    e.line(m, key, landing, other)

# 36, 44, 54, 58, 59, 62: the gold strike and the trace head only
# 6-9 ticks later are a single gesture. Carry it into the original arc.
for m, dt, key, head in ((36, 6, 7, 9), (44, 6, 7, 4), (54, 6, 7, 9),
                         (58, 9, 1, 5), (59, 9, 12, 8), (62, 6, 7, 3)):
    n = e.note(m, key)
    l = e.long(m + dt/384, head)
    e.cut(m, key)
    l.ex = True
    l.points.insert(0, (n.tick, n.cell, n.width, True))

# 52: the inner swipes start opposite the side that is lifting.
for m, way in ((52, 'R'), (52.5, 'L'), (52.875, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m) + 12:
            n.flick = way

# 55, 63: the directional releases feed directly into two guided
# flicks. Sweep along the floor before returning for the next slide.
for m in (55, 55.25, 55.5, 63, 63.25, 63.5):
    e.long(m, 7, end=True).air = ''

# 61, 66: the straight trace runs travel right in 75 ms from a real
# gold tap. Keep one fast swipe each, just like the shorter pairs.
e.swipe(61.375, 1, 'R', head='CHR')
e.swipe(66, 6, 'R', head='CHR')
# 67.5: restore the first intermediate trace on the matching left swipe.
e.add('FLK', 67.5 + 3/384, 5, 7, flick='L')

# 68: the full-width tap supplies the left hold as the right lets go.
# 69: the two full-width accents have opposite lifts, one per hand.
e.cut(68.5, 1)
e.long(68.5, 1).ex = True
e.air(69.625, 9, 'AUR')

# 0-10: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x, y in ((0.25, 0, 5), (1.25, 11, 8), (2.25, 0, 5), (6.5, 3, 0), (8, 0, 0), (10.5, 11, 8)):
    e.line(m, x, m+0.375, y)
# 0-8: bring each raised hand back on its next tap after the gap.
for m, x, y in ((0.75, 11, 9), (1.75, 0, 4), (2.75, 11, 9), (4.5, 11, 11), (8.5, 3, 0)):
    e.line(m, x, m+0.25, y)
# 4 and 8: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((4.875, 0), (8.875, 11)):
    e.line(m, x, m+0.25, x)
# 7: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(7.125, 0, 7.375, 0)
save(e, 719, 30)
