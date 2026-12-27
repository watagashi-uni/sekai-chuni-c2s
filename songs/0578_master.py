"""ハローセカイ MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 1-5: one wide key, then a guide over the whole field with a
# hole that opens and closes in four measures, traces on every
# quaver along both edges. Both hands stay down and are pushed
# apart and let back: a SLIDE each, with a step on every trace.
e.cut(1, 8)
e.clear(1.1, 5.01, ('FLK',))
left, right = [(1, 0, 8)], [(1, 8, 8)]
for n in e.source.notes:
    if n.trace and e.t(1) < n.tick <= e.t(5):
        w = 8 if n.width > 8 else round(n.width)
        if n.cell < 1: left.append((n.tick/384, 0, w))
        if n.cell+n.width > 15: right.append((n.tick/384, 16-w, w))
e.slide(*left)
e.slide(*right)

# 45: one key pulled apart into two strips. A half for each hand,
# which takes over the drawn width at once.
e.cut(45.375, 7)
for arm in [l for l in e.c.longs if l.tick == e.t(45.375)]:
    x = 5 if arm.points[-1][1] < 5 else 8
    arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+3, *arm.at(arm.tick+3)[:2], False)]
    arm.ex = True

# 6: the melody ends going up and nothing follows for a measure.
# 23-25: the strip lifts and the same hand comes down on the same
# keys, the other hand holding. 46: both hands up and out.
e.kind(6.375, 13, 'CHR')
e.line(6.375, 13, 7.25, 9)
e.line(23.375, 0, 23.75, 0)
e.line(24.375, 13, 24.75, 13)
e.line(25.375, 0, 25.75, 0)
e.kind(45.875, 0, 'CHR')
e.kind(45.875, 13, 'CHR')
e.line(45.875, 0, 46.125, 6)
e.line(45.875, 13, 46.125, 13)

# 23, 24 and 25: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((23.75, 0), (24.75, 11), (25.75, 0)):
    e.line(m, x, m+0.25, x)
# 51-54: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x in ((51, 11), (51.25, 11), (52, 0), (52.25, 0), (53, 11), (53.25, 11), (54, 0), (54.25, 0)):
    e.line(m, x, m+0.1875, x)
# 54: carry the right flick straight up to the next tap.
e.line(54.75, 11, 55, 11)
# 55 and 57: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((55.25, 11, 12), (57.25, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 578, 28)
