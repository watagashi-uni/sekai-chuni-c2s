"""Cool Me Down MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 16 and 88: one hand stays at the middle seam while the
# other taps. Continue the original hold at 16. Mirror the
# stepped expansion on the left for the trace start at 88.
e.drop(15, 8)
for m in (16, 88):
    e.clear(m, m+1.01, ('FLK', 'CHR'), keys=(8, 16) if m == 16 else (0, 8))
    pts = [(15, 8, 3)] if m == 16 else []
    for i, w in enumerate((3, 4, 5, 7, 8)):
        t = m+i/4
        if i:
            pts.append((t-2/384, *pts[-1][1:3], False))
        pts.append((t, 8 if m == 16 else 8-w, w))
    e.slide(*pts, ex=m == 88)

# 18 and 90: one broad hit splits in two. Place each hand
# before the fork while retaining both full original arms.
for m in (18, 90):
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            x = 3 if arm.points[1][1] < 3 else 8
            arm.points[:1] = [(arm.tick, x, 5, True), (arm.tick+2, 3, 10, False)]
            arm.ex = True
    e.line(m-.25, 0, m, 3)
    e.line(m-.25, 11, m, 11)

# 26-29 and 98-101: the same hand stays down through seven
# narrowing guides. Repeat the first pulse at every trace and
# leave the opposite taps and real ups free.
for m, x in ((26, 0), (28, 11), (98, 11), (100, 0)):
    arm = e.long(m, x)
    pulse = arm.points[1:]
    for i in range(1, 7):
        e.cut(m+(i+1)/4, x)
        arm.points.extend((t+96*i, a, w, v) for t, a, w, v in pulse)

# 29, 61 and 101: follow the short return on the free side
# into the actual upward trace. No separate rub at the end.
for m, x, y, z, w in ((29.625, 3, 5, 0, 5), (61.375, 5, 9, 5, 6),
                       (101.625, 9, 7, 11, 5)):
    e.cut(m, x)
    e.clear(m, m+.13, ('FLK',))
    e.slide((m, x, 6 if m == 61.375 else 4), (m+.0625, y, 4),
            (m+.125, z, w), air='AIR')

# 50-53: the middle pulses already ride the two long
# curves. Only the side zigzags are new held paths.
for m, a, b in ((50.25, 13, 11), (52.25, 0, 3)):
    e.cut(m, a)
    e.cut(m+.875, b)
    e.slide(*((m+i/8, b, 2) if i%2 else (m+i/8, a, 3) for i in range(8)))

# 35 and 39: a three-panel touch on the centre two can clip
# the next right note in the trill. Protect just that return.
for m in (35.5625, 39.5625):
    e.kind(m, 9, 'CHR')
save(e, 425, 29)
