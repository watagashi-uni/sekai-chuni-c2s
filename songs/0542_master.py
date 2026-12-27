"""Blackjack MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 0-2: the paired up flicks land on the next pair of side
# flicks after the two hands cross. At 31 and 35 one hand
# stays above the floor while the other strip keeps moving.
for m in (0, 1, 2):
    for k in (3, 12): e.line(m, k, m + .625, k)
e.line(31, 12, 31.625, 12)
e.line(35, 12, 35.5, 12)

# 4-7: a plain trace follows each release by three ticks
# on keys still under the same fingertip. Carry the held
# edge through it without a separate flick. Keep all the
# original short holds and the free hand's lifts.
for n in e.source.notes:
    if n.trace and 4 <= n.tick/384 < 8:
        l, = [a for a in e.c.longs if a.last == n.tick - 3]
        e.cut(n.tick/384, round(n.cell))
        l.points[-1] = (n.tick, *l.points[-1][1:])

# 12: the six side accents alternate, giving each hand
# a sixth of a measure to return.
e.air(12 + 2/3, 9, 'AUR')
e.air(12.75, 5, 'AUL')
# 19 and 44: one pickup drives both branches. Keep both
# courses and the single lift where the first pair meets.
for m in (19.6875, 44.5):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m): l.ex = m == 44.5
# 3, 23, 32 and 58: keep the gold starts of all four sweeps.
for m, k in ((3.75, 10), (23.75, 12), (32.75, 10), (58.75, 10)): e.long(m, k).ex = True

# 35: the short strokes stay on the floor beside the fast
# alternating taps. At 36 follow the two sharp reversals.
for m, x, step, y in ((35.625, 7, 9, 11), (35.875, 4, 2, 0)):
    e.cut(m, x)
    e.cut(m + .125, y)
    e.glide(5, (m, x), (m + 1/12, step), (m + .125, y))
e.cut(36.5, 5)
e.cut(36 + 17/24, 1)
e.glide(4, (36.5, 5), (36 + 7/12, 1), (36.625, 5), (36 + 17/24, 1))

# 45-47: the repeated gold traces never leave their outside
# guide. Hold each side until the change. The hand in the
# middle keeps all twelve real strikes and the overlapping
# traces immediately after them.
e.c.longs = [l for l in e.c.longs if not e.t(45) <= l.tick < e.t(48)]
e.clear(45, 48, keys=(0, 5))
e.clear(45, 48, keys=(11, 16))
for m, end, x in ((45, 46, 12), (46, 47, 1), (47, 47.875, 12)):
    e.hold(m, end, x, 3, ex=True)

for i in range(12):
    m = 45.125 + i/4
    e.cut(m, 7)
    e.hold(m, m + 1/96, 7, 2)

# 9-13, 29, 49-51 and 55-56: keep the wide original notes.
# The free hand has the exposed side. Protect each side lift
# where the wide contact can trigger it ahead of the beat.
for m in (29, 49, 50):
    for t in (.625, .875): e.kind(m + t, 7, 'CHR')

# 0, 1 and 2: carry the paired flicks over the gap to the two new
# heads.
for m, x, y in ((0.625, 3, 0), (0.625, 8, 11), (1.625, 1, 0), (1.625, 8, 9), (2.625, 0, 0),
                (2.625, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 4: hold both flicks up to the next chord.
e.line(4, 0, 4.125, 1)
e.line(4, 9, 4.125, 9)
# 23: open out from the paired lifts to the next chord.
e.line(23, 5, 23.5, 0)
e.line(23, 8, 23.5, 9)
# 37 and 38: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((37.875, 9, 13), (38.875, 1, 0)):
    e.line(m, x, m+0.125, y)
# 39: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(39.4375, 5, 39+7/12, 3)
save(e, 542, 30)
