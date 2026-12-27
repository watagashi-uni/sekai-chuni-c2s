"""このふざけた素晴らしき世界は、僕の為にある MASTER"""
from song import *
e = start()
# 1-4: only the first block on each side has a played
# head. Stay still on the treads, crossing each wide seam
# once. The second staircase ends on its last edge flash.
for start, xs in ((1, (0, 3, 5, 8)), (3, (13, 11, 8))):
    pts = []
    for i, x in enumerate(xs):
        m = start+i/2
        e.drop(m, x)
        pos = 10 if x == 11 else x
        pts.append((m, pos, 3))
        if i+1 < len(xs):
            pts.append((m+.4375, pos, 3, False))
    pts.append((m+.5, pos, 3))
    if start == 3:
        e.cut(4.5+1/64, 7)
        pts.append((4.5+1/64, 7, 3))
    e.slide(*pts)

# 4-6: the paired flashes lead inwards, then the hand
# sweeps away from independent short holds. Give the first
# run in each direction an extra panel of travel at its end.
for m in (4.5, 4.75):
    e.note(m+1/64, 1).flick = 'R'
n = e.note(4.75+1/64, 7)
n.kind, n.flick = 'FLK', 'L'
e.place(5.25, 9, 10, 4)
e.place(6.25, 3, 2, 4)

# 8-14 and the reprise: keep the true offbeat repetitions.
# Protect those close to the travelling finger and lift the
# free hand to the next outside note across the pause.
for m, x in ((8.5625, 0), (9.25, 7), (9.6875, 12), (10.25, 7),
             (13.25, 5), (13.6875, 0), (14.25, 5), (44.25, 5),
             (44.75, 5), (46.25, 5), (47.25, 5), (50.25, 5), (51.25, 5)):
    e.kind(m, x, 'CHR')
e.line(8, 11, 8.5, 12)
e.kind(8.75, 7, 'CHR')
e.line(8.75, 7, 9, 5)
e.line(12.5, 5, 12.75, 0)
e.line(12.5, 11, 12.75, 12)

# 15: divide the shared attack according to the initial
# outward motion, keeping the crossing and both tremors.
for arm in e.c.longs:
    if arm.tick == e.t(15):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]

# 25-28: two slow traces after each short hold move only
# two or three panels. Continue that finger through its
# guide; preserve the next independent attack on the other
# hand. Taper the end where the two gestures pass close.
e.c.crushes = [p for p in e.c.crushes if not e.t(25) <= p.tick < e.t(28.5)]
e.clear(25, 28.51, ('FLK',))
for m, x, y, w in ((25, 12, 10, 3), (25.25, 5, 3, 4), (25.5, 11, 9, 3),
                    (25.75, 4, 1, 4), (26, 9, 8, 3), (26.25, 3, 0, 4),
                    (26.5, 7, 5, 3), (27, 0, 3, 4), (27.25, 12, 9, 4),
                    (27.5, 1, 4, 4), (27.75, 11, 8, 4), (28, 3, 5, 3),
                    (28.25, 9, 7, 4)):
    arm = e.long(m, x)
    arm.kind = 'SLD'
    arm.points.append((e.t(m+.25), y, w, True))

# 28: the outer flashes are already covered by the matching
# lifts. At 29-32 only the portions beyond the tips need
# flicks. Allow the releasing hand to move straight out.
e.clear(28.75, 28.8, ('FLK',))
for m, x, y in ((29.75, 4, 4), (29.75, 9, 11), (30.5, 12, 13),
                (31.75, 3, 2), (31.75, 8, 9), (32.5, 0, 0)):
    e.place(m+1/96, x, y, 3)

# 41-43 and 49: take both actual lifts across the gaps.
e.long(42, 0).ex = True
e.line(41.75, 0, 42, 0)
e.kind(43.5, 0, 'CHR')
e.line(43.5, 0, 43.8125, 4)
e.line(43.5, 12, 43.75, 8)
e.line(49, 0, 49.25, 4)
e.line(49, 11, 49.1875, 8)
for m, x in ((49.5625, 9), (49.625, 7)):
    e.note(m, x).flick = 'L'
# 49: space the right-hand pair evenly for a single left swipe.
e.place(49.625, 7, 6, 4)

# 61: the wide left lift is followed by a right-hand up.
e.air(61, 0, 'AUL')

# 65-66: four grounded turns widen one panel at a time.
# The partner repeats on the outside. Lift together at
# each return, never re-striking an intermediate trace.
e.c.lines = [line for line in e.c.lines if line.points[0][0] < e.t(65)]
for m, x, y, w, way in ((65.125, 11, 5, 3, 'AUR'), (65.625, 1, 7, 4, 'AUL'),
                         (66.125, 11, 5, 5, 'AUR'), (66.625, 0, 6, 6, 'AUL')):
    e.clear(m, m+.26, keys=(4, 16) if x == 11 else (0, 12))
    e.slide((m, x, w), (m+1/16, (x+y)//2, w), (m+1/8, y, w),
            (m+3/16, (x+y)//2, w), (m+.25, x, w), ex=True, air=way)

# 27: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(27, 8, 27.25, 12)
# 36: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(36, 0, 36.1875, 4)
# 37: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(37.5, 0, 37.75, 0)
# 47 and 51: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((47.5, 11, 8), (51.5, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 625, 29)
