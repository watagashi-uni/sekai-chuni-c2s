"""三日月ステップ MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 2-6: a wide key with a still guide of an eighth and a flick up
# at its end. Held and lifted.
for m, x, w in ((2.125, 7, 6), (2.5, 9, 7), (4.125, 3, 6), (4.5, 0, 7), (6.125, 7, 6), (6.5, 9, 7)):
    n = e.note(m, x+w/2, ('TAP',))
    c, v = n.cell, n.width
    e.c.notes.remove(n)
    e.clear(m+.12, m+.13, ('FLK',), (c, c+v))
    e.hold(m, m+.125, c, v, air='AIR')

# 9: the strip that ends on the right lifts as well.
e.long(9, 1).air = 'AIR'

# 13 and 15: three strips, one hand after the other, each struck
# where the one before lets go. The tail stops a cell short of
# the next head, or the three run into one.
for m, x, y in ((13, 7, 4), (13.25, 10, 9), (15, 9, 9), (15.25, 6, 4)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, 3, True)

# 34: one key pulled apart into two strips, a half for each hand.
e.cut(34.5, 8)
for arm in [l for l in e.c.longs if l.tick == e.t(34.5)]:
    arm.points[0] = (arm.tick, 4 if arm.points[-1][1] < 4 else 8, 4, True)
    arm.ex = True

# 38: a box of a 64th is the picture of a key.
e.drop(38.125, 8)
e.add('TAP', 38.125, 5, 6)

# 43: held until the first of four flicks up in the same place,
# then up for all of them.
e.drop(43.875, 2)
e.hold(43.875, 44.125, 0, 5, air='AIR')
for m in (44.25, 44.375, 44.5): e.add('FLK', m, 0, 5)
e.bounce(44.125, 2, 44.5)

# 48: a strip opens from the middle over the whole field, flicked
# up on every eighth on the way. One hand holds its left half to
# the end, the other lets go of the right half at the first flick
# and stays up, a plate for each of the others. The jerks of a
# tick at each flick are left out.
e.clear(48.12, 48.38, ('FLK',))
e.drop(47.875, 8)
e.slide((47.875, 6, 2), (48.125, 4, 4, False), (48.5, 0, 8))
e.slide((47.875, 8, 2), (48.125, 8, 4), air='AIR')
e.line(48.125, 10, 49, 8)
e.plates((48.25, 8, 5, 5), (48.375, 8, 7, 5), (48.5, 8, 8, 5))
e.line(48.5, 3, 49, 1)

# 57: a key at each edge runs into the middle in 45 ms, where a
# strip opens again: a strip for each hand from the edge on.
e.cut(57, 2)
e.cut(57, 13)
e.clear(57.01, 57.02, ('FLK',))
e.drop(57.03125, 8)
e.slide((57, 0, 5), (57+12/384, 5, 3), (57.125, 4, 4, False), (57.1875, 2.5, 5.5, False), (57.25, 0, 8), ex=True, air='AIR')
e.slide((57, 11, 5), (57+12/384, 8, 3), (57.125, 8, 4, False), (57.1875, 8, 5.5, False), (57.25, 8, 8), ex=True, air='AIR')

# 64: a key, a trace and a strip on a trace head inside 45 ms.
# One press that slides in and stays down.
for m, x in ((64.125, 11), (64.375, 0)):
    e.cut(m, x+2)
    e.clear(m+.01, m+.02, ('FLK',))
    arm = e.long(m+12/384, 8)
    arm.points.insert(0, (e.t(m), x, 5, True))

# 65: the key is the head of the strip under it.
e.cut(65.875, 8)
e.long(65.875, 8).ex = True

# 80: the single traces of the end go from the right back in.
for m in (80, 80.25): e.note(m, 8).flick = 'L'

# 57, 73 and 75: both hands up, down on the next pair a quarter
# later.
for m, x, m2, y in ((57.25, 2, 57.5, 6), (57.25, 12, 57.5, 14), (73.25, 7, 73.5, 2), (73.25, 13, 73.5, 8),
                    (75.25, 7, 75.5, 2), (75.25, 13, 75.5, 8)):
    e.line(m, x, m2, y)
save(e, 580, 28)
