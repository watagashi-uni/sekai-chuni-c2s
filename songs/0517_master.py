"""メリーゴーラウンド MASTER"""
from song import *
e = start()
e.c.lines.clear()
e.c.crushes.clear()

# 10: the left guide alternately narrows towards either
# side while the right hand taps. Keep its pulses and lift
# the two hands together. No need to rub against the taps.
e.clear(10, 10.51, ('FLK',))
e.slide(*((10+i/16, 5 if i%4 == 3 else 0, 3 if i%2 else 8)
          for i in range(9)), ex=True, air='AIR')
e.kind(11.5, 0, 'CHR')
e.line(11.5, 0, 11.75, 3)

# 13-16: the three notes of each fan travel in 43 ms.
# Keep them as one direct swipe, first outwards, then inwards.
for m, direction in ((13, 'L'), (14, 'R'), (15, 'L'), (16, 'R')):
    for d in (.25, .5, 17/24, .875):
        if m == 16 and d > .5:
            continue
        way = direction if d in (.25, 17/24) else ('L' if direction == 'R' else 'R')
        for n in e.c.notes:
            if n.kind == 'FLK' and e.t(m+d) <= n.tick <= e.t(m+d)+8:
                n.flick = way

# 20: hold the single broad up until the double entry.
e.line(20, 0, 21)

# 21, 29 and 57: one hand returns from the tip, the other
# starts at the real tap. Take the slow shifts in parallel
# and land both hands outside the next pair of attacks.
for m, x, y, a, b in ((21, 0, 4, 8, 12), (29, 12, 8, 4, 0),
                       (57, 0, 4, 8, 12)):
    e.clear(m+.625, m+.76)
    arm = e.long(m+.625, x, end=True)
    arm.points.extend([(e.t(m+.6875), (x+y)//2, 4, True),
                       (e.t(m+.75), y, 4, True)])
    e.slide((m+.625, a, 4), (m+.6875, (a+b)//2, 4), (m+.75, b, 4))

# 25, 33, 53 and 61: swipe inwards off one half of the
# chord. The partner's tap stays on the beat.
for m, way in ((25, 'L'), (33, 'R'), (53, 'L'), (61, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m+5/6) < n.tick <= e.t(m+.875):
            n.flick = way

# 40: carry the double up through the gap into the two arcs.
e.kind(40+43/96, 11, 'CHR')
for x, y in ((0, 0), (11, 7)):
    e.long(41, y).ex = True
    e.line(40+43/96, x, 41, y)

# 47: the guide is on the floor. Keep the straight sweep.
e.clear(47.75, 48.01)
e.slide((47.75, 0, 5), (47.75+1/11, 4, 5), (47.75+2/11, 8, 5),
        (48, 11, 5))

# 7: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(7.25, 11, 7+43/96, 12)
# 10: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.land_pair(10.5, 0, 8, 10.75, 5)
# 26, 34, 54 and 62: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((26, 8, 11), (34, 4, 0), (54, 8, 11), (62, 4, 0)):
    e.line(m, x, m+19/96, y)
# 26, 34, 54 and 62: carry the centre slide releases across the gaps to
# the next holds.
for m in (26+43/96, 34+43/96, 54+43/96, 62+43/96):
    e.line(m, 5, m+13/96, 5)
# 45 and 46: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((45.25, 11, 8), (45.75, 0, 3), (46.25, 11, 8), (46.75, 0, 3)):
    e.line(m, x, m+0.125, y)
save(e, 517, 29)
