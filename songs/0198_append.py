"""グッバイ宣言 APPEND"""
from song import *
e = start()
# 25, 29, 33, 37: pairs of traces after a tap follow the guide
# across the middle. Keep the discrete swipes and match direction.
for m, way in ((25, 'L'), (29, 'R'), (33, 'R'), (37, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m + .25):
            n.flick = way
# 32: each critical tap sweeps left onto its own strip in three or
# six ticks. Start it on the tap and keep the FLKs beyond it. The
# three strips coincide but each has its own judged head in PJSK.
for m, key, dt in ((32, 11, 6), (32.25, 9, 3), (32.5, 8, 3)):
    n = e.note(m, key)
    l = e.long(m + dt/384, 7)
    e.cut(m, key)
    l.kind, l.ex = 'SLD', True
    l.points.insert(0, (n.tick, n.cell, n.width, True))
    if dt == 6:
        l.points.insert(1, (n.tick + 3, 8, 5, False))
# 55.5: three traces leave the right tail towards the left. Next a
# plain tap repeats that motion along a guide, with no lift on the way.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(55.5) < n.tick < e.t(55.75):
        n.flick = 'L'
line, = e.c.lines
assert line.points[0][0] == e.t(55.75)
e.c.lines.remove(line)
e.cut(55.75, 8)
e.cut(55.9375, 0)
e.slide((55.75, 8, 5), (55.9375, 0, 5))
# 68, 68.25: each leftward flick runs onto a strip through a trace
# half way there. Keep the fingers on the ground for these 0.044 s.
# The second hold coincides with the first strip only after the latter
# jumps right. Lift at 68.5, then on the last of the close pairs.
for m, a, b, key in ((68, 5, 3, 0), (68.25, 11, 8, 5)):
    n = e.note(m, a)
    e.cut(m, a)
    e.cut(m + 6/384, b)
    l = e.long(m + 12/384, key)
    l.kind, l.ex = 'SLD', True
    l.points[:0] = [(n.tick, n.cell, n.width, True), (n.tick + 6, b, 5, False)]
    if m == 68.25:
        l.air = 'AIR'
# 72: the wide taps cross a separate moving strip. Keep both.
# 74.375-75: each critical tap has a trace six ticks later mostly
# outside it. Swipe out on alternating sides instead of striking twice.
for i, key in enumerate((0, 12, 1, 11, 0, 12)):
    n = e.note(74.390625 + i/8, key)
    n.kind, n.flick = 'FLK', 'R' if i % 2 else 'L'
# 81, 83: one hand lifts while the other swipes in from the edge.
# Follow the swiping hand and protect the heads reached 0.022 s later.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(81) <= n.tick < e.t(84):
        n.flick = 'R' if e.t(83) <= n.tick < e.t(83.375) else 'L'
for m in (81, 81.375, 83, 83.375):
    e.long(m + .03125, 6).ex = True
# 83.75: the right arc and the central tap lift together. The left
# pair 0.176 s later belongs to the other hand.
e.long(83.75, 12, end=True).air = 'AUR'

# 16: open out from the paired slide releases to the next chord.
e.line(16.5, 3, 16.75, 0)
e.line(16.5, 8, 16.75, 11)
# 18: carry the right flick straight up to the next tap.
e.line(18.75, 12, 19, 11)
# 22: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(22, 0, 22.25)
e.line(22, 11, 22.25, 12)
save(e, 198, 27)
