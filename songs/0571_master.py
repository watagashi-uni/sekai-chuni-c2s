"""偽物人間40号 MASTER"""
from song import *
e = start()
# 1-2: the opening hold travels inward, then the other
# hand hits the wide accent and continues to the left.
# Keep the two real attacks and follow both ground guides.
e.c.lines.clear()
e.c.crushes = [c for c in e.c.crushes if c.tick >= e.t(2)]
e.clear(1.75, 2)
e.cut(2, 0)
arm = e.long(1.625, 12)
arm.kind = 'SLD'
arm.points.extend([(e.t(1+19/24), 11, 4, True), (e.t(1+5/6), 9, 4, True)])
e.glide(4, (1.875, 5), (1+11/12, 3), (1+23/24, 1), (2, 0), ex=True)

# 4-8: the held hand moves out through the original trace
# flicks. Carry the other hand up to its next attack.
e.line(4, 0, 4+5/24, 3)
e.line(6, 12, 6+5/24, 9)
e.long(7.25, 0).ex = True
e.line(7, 0, 7.25, 0)
e.line(7.25, 12, 8, 11)

# 11, 15 and 19: keep the shakes; hold the releases across
# the gaps to the following chord or the next raised tap.
e.line(11.75, 5, 12, 11)
e.line(15.75, 8, 16, 12)
e.kind(19, 0, 'CHR')
e.line(19, 0, 19.25, 5)
e.line(19.25, 5, 19.5, 11)

# 27-28: each half has one attack. The five headless
# flashes in the speed change are a stationary extension.
# Show the pulses on the held strip, retaining the other up.
for x in (0, 8):
    e.cut(27.5, x)
e.long(27.5, 8).ex = True
arm = e.long(27.5, 0)
for i in range(7, 12):
    part = e.long(28+i/24, 0)
    arm.points.append(part.points[-1])
    e.c.longs.remove(part)

# 36-38: an open bar followed by two pairs of actual lifts.
e.line(36.5, 0, 37)
for m, x, dest, y in ((37, 0, 37.25, 0), (37, 8, 37+5/24, 11),
                      (37.5, 0, 37+17/24, 0), (37.5, 8, 37.75, 11)):
    e.long(dest, y).ex = True
    e.line(m, x, dest, y)

# 39-45: sweep the last flash from each moving accent in
# its actual direction. The right attacks also move left.
for m in (39, 41, 44.5):
    e.note(m+1/64, 5).flick = 'L'

# 47-48: each pair of flashes is part of the same outward
# lift, just 17 and 33 ms later. Never flick on a slide tip.
e.clear(47, 48.375, ('FLK',))

# 53: the right hand lifts back to the outer start before
# the last long, flashing centre passage.
e.long(53.25, 12).ex = True
e.line(53, 12, 53.25, 12)

# 16 and 18: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((16.25, 9), (18.25, 3)):
    e.line(m, x, m+0.25, x)
# 31: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(31.5, 3, 31.625, 0)
e.line(31.5, 9, 31.625)
# 32: hold both flicks up to the next chord.
e.line(32, 0, 32.125, 3)
e.line(32, 12, 32.125, 11)
# 45: carry the right flick straight up to the next slide.
e.line(45.625, 11, 46, 8)
save(e, 571, 29)
