"""Sympathy MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 36: the up trace over the whole field is the release of the
# strips that fill it, not a swipe on their tails.
e.cut(36, 8)
e.long(35, 0).air = 'AIR'

# 67-68: the third run in from the right goes on as a strip,
# and so does its answer from the left. The tap, the trace and
# the trace head are 20 ms apart: one press from the tap.
for m, x, via, y in ((67.875, 13, 9, 8), (68.25, 0, 3, 6)):
    n, q = e.note(m, x), e.note(m+1/64, via if via == 3 else 10)
    arm = e.long(m+1/32, y)
    arm.points[:0] = [(n.tick, n.cell, n.width, True), (q.tick, q.cell, q.width, False)]
    arm.ex = True
    e.c.notes = [k for k in e.c.notes if k is not n and k is not q]

# 7 and 60: both arms open outwards and lift a quarter before
# the next section. 37 and 38: the two pairs up around the
# widening taps. Land each hand on its own next key.
for m, m2, x, y, u, v in ((7.75, 8, 0, 0, 12, 12), (37.875, 38.25, 0, 5, 12, 9),
                          (38.875, 39.125, 0, 6, 12, 13), (60.75, 61, 3, 0, 12, 12)):
    if m == 38.875: e.kind(m, u, 'CHR')
    e.line(m, x, m2, y)
    e.line(m, u, m2, v)

# 8-14: sustain the flicks over the offbeats on the other side. Land on
# the next hit for that hand.
for m, x, y in ((8.625, 1, 3), (10.375, 0, 1), (12.625, 11, 9), (14.375, 12, 11)):
    e.line(m, x, m+0.25, y)
# 20 and 21: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((20.5, 3, 0), (21.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 22: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(22.5, 3, 22.75, 0)
# 26 and 61-65: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((26, 11, 11), (61.875, 3, 4), (63.875, 9, 12), (65.875, 9, 8)):
    e.line(m, x, m+0.25, y)
# 45 and 46: alternate the flicks over the rests, starting on the left.
for m, x, y in ((45.75, 0, 0), (46.25, 8, 11), (46.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 51 and 63: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((51.75, 0, 0), (63.375, 12, 11)):
    e.line(m, x, m+0.25, y)
save(e, 605, 28)
