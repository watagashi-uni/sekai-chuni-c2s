"""少女A MASTER"""
from song import *
from draft import guard, trail
e = start()

# 1, 3: all three pulses fit under a stationary finger. Keep their
# timing visible on a gold strip instead of three narrow red attacks.
for m in (1, 3):
    for i in (1, 2, 3): e.cut(m + i/4, 7)
    e.slide((m + .25, 7, 2), (m + .5, 7, 2), (m + .75, 7, 2), ex=True)

# 7 and 38: lift from the closing fan and the last expanding arc
# across their rests, landing on the next strike.
e.line(7.5, 7, 8, 8)
e.long(39, 5).ex = True
e.line(38.5, 7, 39, 5)

# 32-36: follow the centre guide from the first right tip to the
# first trace head. Each hand that flicks outwards has half a measure
# above the other strip before it comes back to the next contact.
first = e.long(32, 12)
arm = e.long(32.5, 6)
first.points.extend(arm.points)
first.air = arm.air
e.c.longs.remove(arm)
for j in range(6):
    m = 32.5 + j/2
    e.line(m, 1 if j % 2 == 0 else 13, m + .5, 7)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(36.5), e.t(141)):
        e.c.crushes.extend(trail(g))

# 46-47: the middle finger can stay down while the other hand lifts.
# Take the wide repeated strike on its right half, clear of the hold.
e.long(46, 8).ex = True
e.place(47, 8, 8, 8)
e.line(47.5, 7, 48, 9)

# 48, 64, 101 and 117: the other hand covers the intervening attacks.
# Keep the actual paired lifts and the releases before the next beat.
e.air(48, 12, 'AUR')
e.air(64, 2, 'AUL')
e.long(101.75, 7, end=True).air = 'AIR'
e.long(117.25, 1).air = 'AIR'

# 112 and 114: as the shakes widen the previous hand can brush the
# first four-key pickup. Keep the original side and make it gold.
e.long(112.25, 1).ex = True
e.long(114.25, 13).ex = True

# 97-111 and 129-136: the gold hits give the unjudged curves their
# heads. Keep all their width changes, down to the rapid final shake.
for m, k in ((97.75, 8), (99.75, 8), (103, 7), (103.5, 7),
             (111, 1), (111.5, 14), (129.75, 13), (132.25, 8),
             (133.25, 6), (133.75, 1), (136.75, 1)):
    e.cut(m, k)
    e.long(m, k).ex = True

# 39-46: each new phrase starts on the hand that was tapping, with
# the old hand taking over the taps. Keep those separate edge attacks.
# 56-61 and 112-117: successive shakes are alternating short strikes,
# even when the later, wider ones overlap. Preserve every attack and
# internal shake. The single held taper at 88-95 still runs through.
parts = [l for l in e.c.longs if e.t(39) <= l.tick < e.t(46)
         or e.t(56) <= l.tick < e.t(62) or e.t(112) <= l.tick < e.t(118)]
for l in parts: e.c.longs.remove(l)
finish(e.source, e.c)
e.c.longs.extend(parts)

# 17 and 25: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((17.75, 12, 9), (25.75, 0, 3)):
    e.line(m, x, m+0.375, y)
# 35 and 36: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((35.5, 0), (36, 11)):
    e.line(m, x, m+0.5, x)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 666, level=30)
