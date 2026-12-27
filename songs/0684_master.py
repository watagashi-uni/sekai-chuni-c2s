"""ファイター MASTER"""
from song import *
e = start()
# m1.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m35: follow both inward guides to the centre trace.
for x, y in ((0, 5), (11, 8)):
    e.carry(35, x, (35 + 4/384, (x+y)//2, 4), (35 + 8/384, y, 3))
# m55: both arms share the wide strike. Show the outward
# flicks by widening from that strike into the two paths.
e.cut(55.875, 7)
for x in (0, 8):
    e.cut(55 + 340/384, x)
    arm = e.long(55.875, x)
    arm.points.insert(1, (e.t(55.875)+4, x, 8, False))
    arm.points[0] = (e.t(55.875), max(1, x), 7, True)
    arm.ex = True

# m5.75: carry the lifts across the gap to the next keys.
e.line(5.75, 0, 6, 0)
e.line(5.75, 8, 6, 12)
e.line(9.75, 0, 10, 0)
e.line(9.75, 8, 10, 12)
e.line(21.75, 0, 22, 5)
e.line(21.75, 8, 22, 12)
e.line(32.75, 0, 33, 0)
e.line(32.75, 9, 33, 13)

# 7, 23 and 51: carry the left-hand slide releases to the next taps
# while the right hand takes the long notes.
for m, x, y in ((7.75, 0, 1), (23.75, 0, 1), (51.75, 0, 0)):
    e.line(m, x, m+0.375, y)
# 9 and 21: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((9, 0, 0), (21, 11, 12)):
    e.line(m, x, m+0.25, y)
# 16: hold both slide releases up to the next chord.
e.line(16.25, 3, 16.4375, 0)
e.line(16.25, 11, 16.4375, 11)
# 25 and 29: alternate the slide releases, starting on the left. Leave
# the ground notes to the opposite hand.
for m, x, y in ((25, 0, 0), (29, 12, 13)):
    e.line(m, x, m+0.25, y)
# 28: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(28.25, 12, 28.5, 12)

# 4.75: the second gold attack reaches to the right of the
# shaking strip. Pass it across for the right-hand lift at 5.
e.long(4.625, 0).ex = True
e.handoff(4.75, 3, 8)

# 38.75, 42.75 and 53: carry the central taps along the guide to the
# side. Keep the lift on the opposite hand.
for m, x, y in ((38.75, 5, 0), (42.75, 7, 12), (53.375, 5, 0), (53.5, 7, 12)):
    e.lead_in(m, x, 8, y)
save(e, 684, 28)
