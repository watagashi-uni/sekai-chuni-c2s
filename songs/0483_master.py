"""アコトバ MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 2-4: the growing ribbon redraws its own body three times.
# Keep the small new trace on each exposed step, the entire
# original figure and the independent crossing branch at 3.
for m, x in ((2.5, 5), (2.75, 8), (3, 11)):
    arm = next(l for l in e.c.longs if l.tick == e.t(m) and l.last <= e.t(4))
    e.c.longs.remove(arm)
    if m < 3:
        e.add('CHR', m, x, 3)
e.long(3, 11).ex = True

# 4-6: three narrow floor runs under the opposite hand's
# lift. Every point follows the same straight slope.
for m, x, y in ((4.25, 0, 8), (5.25, 12, 4), (6.25, 0, 8)):
    e.cut(m, x)
    e.cut(m+.25, y)
    e.slide((m, x, 4), (m+.125, (x+y)//2, 4), (m+.25, y, 4))
# 4: protect the full-width strike as the other hand moves.
e.kind(4.875, 0, 'CHR')
# 7: one full-width hit leads directly into the silent arm.
e.cut(7.25, 0)
e.long(7.25, 11).ex = True

# 12, 16, 28 and 62: the few milliseconds of identical
# flashes after a critical strike are covered by the strike.
for m, x, w in ((12, 0, 16), (16, 0, 16), (28, 0, 16), (62, 5, 6)):
    e.drop(m, x)
    e.add('CHR', m, x, w)
# 12-16: isolated stationary traces sit beside the other hand.
for m, x in ((12.5, 11), (13, 0), (14, 0), (14.5, 11), (15, 0), (16.5, 0)):
    e.kind(m, x, 'CHR')

# 20-23: the guide advances only two panels at a time,
# beside taps on the other hand. Follow it to the actual up.
for m, x, y in ((20.125, 8, 13), (21.125, 8, 13),
                (22.125, 0, 5), (23.125, 0, 5)):
    e.cut(m, x)
    e.clear(m, m+.13, ('FLK',))
    e.slide((m, x, 3), (m+.05, x+2, 3),
            (m+.125, y, 3), air='AIR' if m == 21.125 else '')

# 24-31: lift both shaking tips on the full-width up.
# All later edge traces have explicit ups. Lift that hand
# while the other hand plays the inner staircase.
e.cut(24, 0)
for x in (0, 13):
    e.long(24, x, end=True).air = 'AIR'
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(24) < n.tick < e.t(32):
        n.kind, n.air, n.flick = 'CHR', 'AIR', ''
for x, y in ((0, 0), (9, 9)):
    e.kind(34, y, 'CHR')
    e.line(33.75, x, 34, y)

# 45: one centre hit starts all ten contiguous full-width
# flashes. Keep the speed pattern but hold through the whole
# effect. The short headless fragments have no fresh attacks.
e.cut(45.5, 7)
e.c.longs = [l for l in e.c.longs if not e.t(45.5) <= l.tick < e.t(46)]
e.slide((45.5, 7, 2), (45.5+2/384, 0, 16, False),
        (45.625, 0, 16), (45.875, 0, 16), (46, 0, 16), ex=True)

# 55-59: full-width critical hits start the silent holds
# and curves. Keep a genuine middle strike on the free hand.
for m, a, b in ((55, 11, 5), (57, 0, 5), (59, 3, 13)):
    for t, x in ((m+.125, a), (m+.375, b)):
        e.cut(t, 0)
        e.long(t, x).ex = True
# 60: hold the flashing centre and lift off its right edge.
n = e.note(60.875, 0)
n.cell, n.width = 12, 4
e.long(60.875, 4).ex = True

# 65: the left trace and the very short right strike form
# one pair. Follow the left head into the expanding picture.
e.cut(65.5, 0)
e.drop(65.5+2/384, 12, end=True)
e.add('TAP', 65.5, 12, 4)
arm = e.long(65.5, 0)
arm.points[0] = (arm.tick, 0, 4, True)
arm.ex = True

# 21-30: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((21.75, 13, 11), (24.5, 11, 9), (25, 0, 4), (25.5, 11, 9), (26, 0, 4), (26.5, 11, 9),
                (28.5, 0, 1), (30, 11, 12)):
    e.line(m, x, m+0.25, y)
# 30 and 31: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((30.5, 0, 1), (31, 11, 12)):
    e.line(m, x, m+0.25, y)
# 36: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(36, 0, 36.1875, 4)
# 47 and 49: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((47.5, 3, 4), (49.5, 11, 9)):
    e.line(m, x, m+0.25, y)
# 55 and 57: alternate the hold releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((55.375, 11, 8), (57.375, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 483, 29)
