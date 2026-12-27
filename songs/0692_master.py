"""ぼかろころしあむ MASTER"""
from song import *
e = start()
e.c.lines.clear()

# 2.5 and 4.5: follow the gold attack to the middle, return and keep
# contact until the original hold releases. Mark the guide end
# with a relay, with no extra strike there.
for m, x in ((2.5, 0), (4.5, 11)):
    e.cut(m, x)
    e.drop(m + .125, x)
    e.glide(5, (m, x), (m + .0625, 5), (m + .125, x), (m + .25, x), ex=True)

# 5 and 7: one centre strike splits in two. 9 and 11 are the inverse.
# Use a fractional control in the held arm at the meeting so the reader
# does not swap it with the other hand's simultaneous release.
for l in e.c.longs:
    if l.tick in (e.t(5), e.t(7)):
        l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)
    if l.tick in (e.t(9), e.t(11)) and len(l.points) == 3:
        l.points[1] = (l.points[1][0], 5.25, 5.5, False)

# 6, 8, 12: carry the half-width lifts over the opposite double taps.
# 13-17: the same hand comes back on a narrow attack or strip while
# the other follows its long moving curve.
for m, x, y in ((6, 10, 9), (8, 1, 5), (12, 10, 9),
                (13, 12, 13), (14, 2, 5), (15, 2, 5), (16, 13, 10), (17, 2, 2)):
    if m not in (14, 16): e.kind(m, x, 'CHR')
    if m == 17: e.long(17.375, 2).ex = True
    e.line(m, x, m + .375, y)

# 29 and 45: the two guides cross in 231 ms. Sweep straight off the
# vibrating tips and lift on the outside, without a new pair of heads.
# Leave the subsequent stop and its first real attacks unchanged.
for m in (29, 45):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m + .75) < n.tick <= e.t(m + .875):
            first = n.tick == e.t(m + .75) + 16
            n.flick = 'R' if (n.cell < 8) == first else 'L'
            if n.tick == e.t(m + .875): n.air = 'AIR'

# 44, 59: the repeated up flicks have 231 ms between them. Keep both.
e.air(44, 7)
e.air(59.4375, 7)

# 10: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(10.5, 0, 10.75, 0)
# 19: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(19, 1, 19.375, 4)
# 28: carry the paired lifts over the gap to the two new heads.
e.line(28.875, 0, 29.5, 0)
e.line(28.875, 11, 29.5, 11)
save(e, 692, 30)
