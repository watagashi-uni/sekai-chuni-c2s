"""Bad Apple!! feat.SEKAI MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()

# 0, 2 and 35: follow the real lifts to the next chord.
for m, x, y in ((0, 12, 9), (2, 0, 3), (35.75, 0, 0), (35.75, 11, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 11: the floor guide turns sharply, returning only as far
# as the last trace. Lift before the real chord on 12.
e.cut(11.5, 0)
e.slide((11.5, 0, 4), (11.5+1/11, 4, 4), (11.75, 11, 4),
        (11.84375, 7, 4), (11.9375, 3, 4))

# 17 and 21: the next arc starts in the opposite hand.
for m, x, y in ((17, 7, 9), (21, 5, 4)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, 3, True)

# 63: two invisible copies lie exactly over the full-width
# hold during the scroll jump. Press only the one with the up.
e.c.longs = [l for l in e.c.longs if l.tick != e.t(63) or l.air]

# 70: sweep across the unbroken row of traces to the right.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(70) < n.tick <= e.t(71):
        n.flick = 'R'
# 71: each pair of guides meets at adjacent short traces.
# Use the two hands in turn, keeping a panel between tips.
e.clear(71+1/384, 72)
e.cut(71, 0)
e.cut(72, 13)
for i, (a, x, y) in enumerate(((0, 5, 9), (1, 7, 11), (3, 8, 12), (4, 9, 13))):
    t = 71+i/4
    b = x-3
    e.slide((t, a, 2), (t+38/384/(b-a), a+1, 2), (t+38/384, b, 2))
    e.slide((t+38/384, x, 3), (t+67/384, x+2, 3), (t+.25, y, 3), ex=True)

# 73: one independent trace pickup with a stationary partner.
# 76-79: stay down on the left edge while the right hand taps.
e.drop(73.375, 5)
e.slide((73.375, 5, 3), (73.421875, 7, 3), (73.46875, 9, 3), ex=True)
e.cut(76, 0)
e.clear(76, 79.01, ('FLK',))
e.hold(76, 79, 0, 3)

# 79: the shorter one-panel steps lose their last flick
# during an uninterrupted swipe. Follow both original guides
# without pulling the right hand across the left-hand taps.
for m, x in ((79.5, 7), (79.75, 9)):
    e.clear(m, m+.11, keys=(6, 16))
    e.slide((m, x, 3), (m+3/64, x+2, 3), (m+3/32, x+4, 3))

# 4 and 6: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4, 12, 8), (6, 0, 4)):
    e.line(m, x, m+0.25, y)
# 32 and 34: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32.5, 0, 5), (34.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 36, 37 and 38: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((36.5, 11, 8), (37.5, 0, 3), (38.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(46.5, 0, 46.75, 3)
save(e, 501, 29)
