"""Worlders MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 0, 50, 58 and 63: one key pulled apart into two strips. A half
# of it for each hand, no key of its own on top.
for m, x, w in ((.625, 7, 2), (50.5, 0, 16), (58, 5, 6), (63, 5, 6)):
    e.cut(m, x+w/2)
    pair = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.at(l.tick+30)[0])
    h = max(2, w//2)
    for arm, y in zip(pair, (x+w//2-h, x+w//2) if w > 2 else (6, 8)):
        arm.points[0] = (arm.tick, y, h, True)
        arm.ex = True
    if w == 16:
        # Wider than half the field they lie on each other.
        for arm, side in zip(pair, (0, 1)):
            arm.points = [(t, 8 if side else 0, 8, s) if y > 8 else (t, a, y, s) for t, a, y, s in arm.points]

# 37 and 44: the key is the head of the strip under it.
for m, x in ((37.375, 13), (44.375, 9)):
    e.cut(m, x)
    next(l for l in e.c.longs if l.tick == e.t(m)).ex = True

# 13: three strips, left, right, left, each struck where the one
# before lets go. The tail stops a cell short of the next head, or
# the three run into one.
for m, x, y in ((12.875, 6, 4), (13.125, 10, 9)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, 3, True)

# 36: three traces that lead back to the right.
for m, x in ((36.625, 2), (36.75, 5)): e.note(m, x).flick = 'R'

# 38: the hands take turns to hold a key, and at the end of each
# hold run on to where they hold next, two traces in 28 ms.
# Each hold ends with that step.
e.clear(38.38, 38.77, ('FLK',))
arm = e.long(38.1875, 13)
arm.points.append((e.t(38.375)+6, 9, 4, True))
for m, x, y in ((38.375, 0, 3), (38.5, 9, 12), (38.625, 3, 5)):
    old = e.long(m, x+1)
    e.c.longs.remove(old)
    e.slide((m, x, 4), (m+.125, x, 4), (m+.125+6/384, y, 4), ex=True)

# 39: the right hand steps over the keys and rests on each for an
# eighth, never leaving the glass: a strip in five steps.
e.cut(39.125, 10)
e.c.longs = [l for l in e.c.longs if not (l.kind == 'HLD' and e.t(39.13) < l.tick < e.t(39.55))]
e.slide((39.125, 9, 4), (39.125+6/384, 12, 4), (39.25, 12, 4), (39.25+6/384, 8, 4), (39.375, 8, 4),
        (39.375+6/384, 11, 4), (39.5, 11, 4), (39.5+6/384, 7, 4), (39.625, 7, 4), ex=True, air='AIR')

# 59-62: a gold trace at the edge 18 ms after a strip stops just
# short of it: the strip ends out there.
for m in (59.25, 59.75, 60.25, 60.75, 61.25, 61.75, 62.25, 62.75):
    x = 0 if m < 61 else 12
    e.cut(m+4/384, x+1)
    arm = next(l for l in e.c.longs if l.last == e.t(m) and abs(l.points[-1][1]-(3 if x == 0 else 9)) <= 1)
    arm.points.append((arm.last+4, x, 4, True))

# 64: the strip crosses the middle while the other hand strikes
# there and goes on right. In PJSK that key is the head of the
# next strip: the right hand lets go, the left one takes over.
e.cut(64, 6)
arm = e.long(63.5, 9)
t = e.t(64)
rest = [p for p in arm.points if p[0] > t]
air = arm.air
arm.points = [(a, x, w, s) if x >= 8 else (a, 8, max(3, x+w-8), s) for a, x, w, s in arm.points if a < t]
arm.points.append((t, 8, 4, True))
arm.air = None
e.slide((64, 4, 4), *((a/384, x, w, s) for a, x, w, s in rest), ex=True, air=air)

# 74: the last two traces close the strips to the middle.
e.clear(74.19, 74.23, ('FLK', 'TAP'))
e.long(71, 1).points += [(e.t(74.1875)+6, 5, 3, True), (e.t(74.1875)+12, 6, 2, True)]
e.long(71, 13).points += [(e.t(74.1875)+6, 8, 3, True), (e.t(74.1875)+12, 8, 2, True)]

# 2, 31, 49 and 67: both hands up and nothing before the next pair.
for m, x, u, m2, y, v in ((2, 0, 12, 2.25, 0, 13), (31.625, 0, 12, 32, 0, 9),
                          (49.875, 3, 12, 50.5, 3, 12), (67, 0, 12, 67.25, 2, 12)):
    e.line(m, x, m2, y)
    e.line(m, u, m2, v)

# 10 and 26-28: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((10.25, 12, 8), (26, 0, 3), (27, 8, 8), (28, 11, 12)):
    e.line(m, x, m+0.1875, y)
# 10: keep the left hand up from the slide release to the next slide
# while the right takes the intervening tap.
e.line(10.625, 4, 10.875, 4)
# 14 and 16: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((14.75, 7, 13), (16.75, 4, 0)):
    e.line(m, x, m+0.25, y)
# 23, 27, 33, 41 and 57: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((23, 12, 8), (27.375, 9, 8), (33.5, 12, 12), (41.5, 0, 0), (57.625, 12, 11)):
    e.line(m, x, m+0.25, y)
# 38, 63 and 65: sustain the releases over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((38.875, 12, 9), (63.25, 11, 8), (63.75, 0, 4), (65.25, 11, 11)):
    e.line(m, x, m+0.25, y)

# 37.375: release the left curve on the upward trace as the right hand
# takes the gold head of the next path.
e.air(37.375, 5)
save(e, 579, 28)
