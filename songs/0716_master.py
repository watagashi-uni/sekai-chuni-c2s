"""透過する温度 MASTER"""
from song import *
e = start()
e.c.lines.clear()
e.c.crushes.clear()

# 0, 4 and 7: the hand flicks out of the release. The part of
# the flash that lies on the tail is only passed.
for m, x, y, w in ((.75, 3, 3, 2), (.75, 12, 11, 2), (4.75, 3, 3, 2), (4.75, 14, 12, 3), (7, 12, 11, 2)):
    e.place(m+1/96, x, y, w)

# 1 and 3: two arcs with a tap opposite each. The hands swap in
# the middle, on a new head.
for m, x in ((1.75, 8), (3.75, 5)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (arm.last-2, *arm.points[-1][1:])

# 9-13: at the end of an arc the finger runs on by one key. The
# wide flashes are flicks: one to the left where the hands
# cross, then away from the edge, further each time.
for m, x, y in ((9.25, 12, 13), (9.75, 9, 8), (10.25, 9, 11), (11.25, 7, 8)):
    e.clear(m+1/192, m+1/48, ('FLK',))
    arm = e.long(m, x, end=True)
    arm.points.append((e.t(m+1/96), y, 3 if y != 11 else 2, True))
e.clear(11.75, 12.8, ('FLK',))
for m, x, w, way in ((10.75, 4, 4, 'L'), (11.75, 8, 3, 'R'), (12.25, 7, 4, 'R'), (12.75, 5, 6, 'R')):
    e.add('FLK', m+1/96, x, w, flick=way)
arm = e.long(9, 3)
arm.points = [arm.points[0], arm.points[-1]]

# 16: the hand slides over to the other one, which holds.
held = e.long(16.375, 8)
held.kind = 'HLD'
held.points = [held.points[0], held.points[-1]]
e.drop(16.5, 0)
e.glide(4, (16.5, 0), (16.5+1/24, 3), (16.5+5/48, 7))

# 17-20: each pair of small gold flashes is one flick outwards.
for m, x, y, way in ((17.25, 3, 1, 'L'), (17.75, 11, 12, 'R'), (18.25, 3, 1, 'L'),
                     (19.25, 9, 11, 'R'), (19.75, 4, 3, 'L'), (20.25, 9, 11, 'R')):
    for t, k in ((m, x), (m+1/96, y)):
        n = e.note(t, k)
        n.kind, n.flick = 'FLK', way

# 31: a slow step to the edge under a guide, with no lift.
e.cut(31.75, 4)
e.cut(31.875, 0)
e.slide((31.75, 4, 4), (31.875, 0, 4))

# 36: each strip lets go into a flick over the other hand's.
# The two to the right start outside the tail.
for m, x in ((36, 8), (36.25, 4)):
    arm = e.long(m, x)
    arm.points = [p for p in arm.points if not p[3] or p[0] in (arm.tick, arm.last)]
for m, x, y, w in ((36.625+1/128, 7, 8, 3), (36.75+1/128, 3, 4, 3)):
    e.place(m, x, y, w)
for m, x in ((36.75+1/128, 4), (36.75+1/64, 5)): e.note(m, x).flick = 'R'

# 39-41: the blocks climb without a new press. Every seam is a
# trace, so one finger stays down and moves over a step at a time.
arm = e.long(39.5, 0)
arm.kind = 'SLD'
arm.points[-1] = (*arm.points[-1][:3], False)
for m, x in ((39.75, 3), (40.25, 5), (40.75, 8)):
    step = e.long(m, x)
    e.c.longs.remove(step)
    arm.points += [step.points[0], (*step.points[-1][:3], m == 40.75)]
arm.air = step.air

# 28: the second arm opens from the strip that the first hand
# holds. The new finger comes down on its own side.
arm = e.long(28.625, 5)
arm.points[:1] = [(arm.tick, 8, 4, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
arm.ex = True

# 16, 18, 20 and 28: both hands go up and stay up over the rest.
for m, x, y, m2 in ((16.75, 0, 5, 17), (16.75, 12, 8, 17), (18.75, 0, 0, 19), (18.75, 13, 7, 19),
                    (20.75, 5, 0, 21), (20.75, 8, 12, 21), (28.75, 1, 0, 29), (28.75, 13, 12, 29)):
    e.line(m, x, m2, y)

# 7: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(7.75, 3, 8, 1)
e.line(7.75, 8, 8)
# 8: carry the paired slide releases over the gap to the two new heads.
e.line(8.75, 1, 9, 3)
e.line(8.75, 8, 9, 12)
# 31 and 37: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((31.75, 9, 12), (37.125, 11, 11), (37.625, 0, 0)):
    e.line(m, x, m+0.125, y)
# 33 and 34: alternate the flicks over the rests, starting on the left.
for m, x, y in ((33.5, 0, 0), (34.5, 12, 11)):
    e.line(m, x, m+0.125, y)
# 35: hold both slide releases up to the next chord.
e.line(35.5, 0, 35.625, 0)
e.line(35.5, 12, 35.625, 12)

# 8: land into a pair of short outward strokes off one gold key.
# Repeat from the next two hits. The same fan precedes the roll at 32.
for m, left, right in ((8, (0, 3), (8, 3)), (8.25, (7, 2), (13, 3)),
                       (8.5, (1, 3), (7, 2)), (32, (3, 2), (11, 2))):
    e.add('FLK', m + 1/96, *left, flick='L')
    e.add('FLK', m + 1/96, *right, flick='R')

# 43.625: keep the central pair under the left hand. Start the
# widening right strip on the exposed three keys and return to the
# full fan over two ticks. Both sides lift at 43.75.
right = e.long(43.625, 10)
right.points[:1] = [(right.tick, 9, 3, True), (right.tick+2, *right.at(right.tick+2), False)]
save(e, 716, 29)
