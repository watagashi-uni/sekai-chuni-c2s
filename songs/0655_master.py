"""リリィララ MASTER"""
from song import *
from draft import path
e = start()
# The draft's four lines all leave ordinary taps, none of
# them a lift. Each guide is followed on the ground below.
e.c.lines.clear()

# 0: six pulses on a standing guide before the first broad
# head, the first and the fourth of them wide. The hand
# stays down through them.
e.clear(.5, .95)
e.slide((.5, 8, 5), (.5+1/24, 9, 3, False), (.5+1/12, 9, 3), (.5+1/6, 9, 3),
        (.75-1/24, 9, 3, False), (.75, 8, 5), (.75+1/24, 9, 3, False),
        (.5+1/3, 9, 3), (.5+5/12, 9, 3), ex=True)
# 4: the three critical traces step left at the same pace.
e.kind(4.75, 3, 'CHR')

# 8: both guides carry the short holds on to the flicks at
# 9. Stay down and lift from there.
e.c.crushes = [p for p in e.c.crushes if not e.t(8.75) <= p.tick < e.t(9)]
e.clear(9, 9.01, ('FLK',))
for x in (0, 11):
    arm = e.long(8.5, x)
    arm.points[-1] = (e.t(9), *arm.points[-1][1:])
    arm.air = 'AIR'

# 10 and 42: the left hand glides in from the edge while the
# right one keeps its taps in the middle. Before it the same
# hand has lifted off the long curve. Land directly on the
# gold slide head, which takes the original edge strike.
for m in (10, 42):
    e.cut(m+1, 7)
    e.cut(m+11/16, 0)
    e.slide((m+11/16, 0, 3), (m+.875, 4, 3), (m+1, 7, 2), ex=True)
    e.line(m+.5, 1, m+11/16, 1)

# 20: the left hand is lifted on the spot to its next accent.
e.line(20.5, 0, 20.75, 0)

# 30: out to the middle and back, one trace a step. The
# broad head at 31 is a new press.
e.cut(30.75, 0)
e.slide((30.75, 0, 3), (30.875, 5, 3), (30.9375, 3, 3), ex=True)

# 32 and 53: a full-width accent is struck while the shaking
# strip of the other hand ends at the edge. Joined, it would
# be no strike at all: the head keeps off the strip's cells.
for m, x, w in ((32, 0, 12), (53, 4, 12)):
    arm = e.long(m, 8)
    arm.points[0] = (arm.tick, x, w, True)

# 32: up from the end of the short slide to the next head.
e.line(32.75, 8, 33, 11)
e.long(33, 12).ex = True

# 36: the held arm goes on across the field as the other one
# comes from the right. Both are down on every trace.
e.clear(36.75, 36.9)
e.long(36, 0).points.extend([(e.t(36.75)+16, 3, 5, True), (e.t(36.75)+32, 5, 5, True), (e.t(36.875), 8, 5, True)])
e.slide((36.75, 11, 5), (36.75+1/24, 8, 5), (36.75+1/12, 6, 5), (36.875, 3, 5))

# 39: the free hand returns to the same half after a beat.
e.line(39, 0, 39.25, 0)

# 41 and 43: two traces on a standing guide after the last
# of the middle taps: that tap is held.
for m in (41, 43):
    e.clear(m+15/16, m+1.01, ('FLK',), (7, 9))
    e.cut(m+.875, 7)
    e.hold(m+.875, m+1, 7, 2)

# 49-52: one hand stands on the narrow guide, the traces are
# its pulses. The other one plays round it and crosses once
# in each half. The hold before 51 ends in a lift.
e.clear(49, 52.4, ('FLK',))
e.cut(49, 7)
e.cut(51, 5)
e.slide((49, 0, 16), (49+1/64, 7, 2, False), *((49+x/16, 7, 2) for x in (3, 6, 10, 15, 19, 22, 26, 28)))
e.slide((51, 0, 13), (51+1/64, 7, 2, False), *((51+x/16, 7, 2) for x in (3, 6, 10, 15, 19, 22)))
e.long(50.75, 13).air = 'AIR'
for g in e.source.longs:
    if g.tick in (e.t(49.75), e.t(51.75)) and g.head:
        arm = next(l for l in e.c.longs if l.tick == g.tick)
        arm.points = path(g)

# 57-62: a full-width accent with a flick on one half, and
# the other half held. One half a hand: struck and lifted
# there, a head for the slide here.
for m, right in ((57, True), (58, False), (61, False), (61.5, True), (62, False), (62.5, True)):
    e.clear(m, m+.01)
    arm = e.long(m, 8)
    arm.points[0] = (arm.tick, 8 if right else 0, 8, True)
    arm.ex = True
    e.add('CHR', m, 0 if right else 8, 8, air='AIR')
# 57, 58 and 60: the two swipes go the way of their guides.
for m, x, way in ((57.5625, 9, 'L'), (57.625, 7, 'L'), (58.5625, 4, 'R'), (58.625, 7, 'R'),
                  (60.625+1/64, 4, 'R'), (60.625+1/64, 10, 'L')):
    e.note(m, x, ('FLK',)).flick = way
# 63: two shaking arms open from one accent, a half each.
for arm in e.c.longs:
    if arm.tick == e.t(63):
        x = 0 if arm.points[1][1] < 5 else 8
        arm.points[0] = (arm.tick, x, 8, True)
        arm.ex = True

# 12: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(12.5, 1, 12.6875, 5)
# 13 and 45: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((13, 12, 11), (45, 1, 0)):
    e.line(m, x, m+0.25, y)
# 13 and 14: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((13.5, 12, 11), (14, 1, 0), (14.5, 1, 0)):
    e.line(m, x, m+0.25, y)
# 43: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(43.875, 12, 44.125, 12)
# 44: keep the left hand up from the flick to the next slide while the
# right takes the two taps.
e.line(44.5, 1, 44.75, 0)
# 45 and 46: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((45.5, 1, 0), (46, 12, 9), (46.5, 12, 9)):
    e.line(m, x, m+0.25, y)
# 50: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(50, 11, 50.25, 11)
# 61 and 62: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((61.25, 11, 8), (61.75, 0, 0), (62.25, 11, 8), (62.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 655, 29)
