"""ヒアソビ MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# m5 and 69. The short gold curves really sit over the
# pulsing centre strip. Keep all the new heads, and pass
# the centre between fingers without narrowing it.

# m18.875. The first pair runs left into the centre before
# the second pair at 19.042 takes the same path back out.
for n in e.c.notes:
    if e.t(18.875) < n.tick < e.t(19) and n.kind == 'FLK':
        n.flick = 'L'

# m20.875. Divide the single centre head between both arms
# of the fan, keeping both ups and the original release.
for l in e.c.longs:
    if l.tick == e.t(20.875):
        l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)

# m31, 35, 57 and 61. Separate the two 24ths for a roll
# with the hand opposite the preceding lift.
for m, step, x, a, b in ((31, 10, 4, 3, 5), (35, 10, 9, 11, 9),
                         (57, 22, 9, 9, 11), (61, 22, 3, 5, 3)):
    e.place(m+step/24, x, a, 2)
    e.place(m+(step+1)/24, x, b, 2)

# m32.875. Right takes the tap, then starts its strip as
# left lifts on the other tail.
e.air(32.875, 8, 'AUR')

# m36-38. Each outside gold runs in via a trace to a new
# centre strip in 56 ms. Start from that hit and keep the
# original head as a visible node and the other hand's lift.
for m in (36, 37, 38):
    for start, key in ((m, 13 if m == 37 else 1), (m+.125, 1 if m == 37 else 13)):
        a = e.note(start, key)
        mid = next(n for n in e.c.notes if n.tick == a.tick+6)
        l = e.long(start+12/384, 7)
        l.kind = 'SLD'
        l.ex = True
        l.points[:0] = [(a.tick, a.cell, a.width, True), (mid.tick, mid.cell, mid.width, False)]
        e.c.notes.remove(a)
        e.c.notes.remove(mid)

# m46. The two taps overlap the edge holds in the source.
# m47.25. Both slides meet at the same point in the slowdown.
# The trace at 47.75 is already the right release. Leaving
# a duplicate node on left swaps their ends on readback.
for l in e.c.longs:
    if l.tick in (e.t(46.5), e.t(47)):
        g = next(g for g in source.longs if g.tick == l.tick)
        l.points = path(g)
        l.air = 'AUR' if g.flick else ''

# m54. The centre left flick goes to the free hand between
# two outside lifts 317 ms apart, as in the mirrored repeat.
# At m56.5 left takes the full hit before right lifts.
e.air(54+124/384, 14)
e.air(54+172/384, 7, 'AUL')
e.air(56.5, 3, 'AUL')

# m62.375. Right takes the swipe beside the left strip.
# m62-64. The side flicks at .625 have two loose traces
# each and no guide. Keep both, even the one only six ticks
# later. The first pair of pickups runs inward at 62 and 63.
e.air(62.375, 9, 'AUR')
for m in (62, 63, 64):
    for n in e.c.notes:
        if e.t(m+.5) < n.tick < e.t(m+.55) and n.kind == 'FLK':
            n.flick = 'L' if m == 62 else 'R'
    mid = next(n for n in source.notes if n.tick == e.t(m+.625)+6)
    e.add('FLK', mid.tick/384, *span(mid.cell, mid.width), flick='R' if m == 63 else 'L')
    # m63-65. The plain trace is covered by the hand on
    # the centre strip. The wider real flick is independent.
    e.cut(m+1, 12 if m == 63 else 2)
    e.long(m+.625, 2 if m == 63 else 14).ex = True

# m70. The two tails fan out in turn, each followed by
# two traces just four ticks apart. Follow those tips on
# the same hand instead of reattacking after each release.
for t, key in ((e.t(70), 7), (e.t(70)+28, 2)):
    l = e.long(t/384, key, end=True)
    for n in source.notes:
        if t < n.tick <= t+8 and n.trace:
            l.points.append((n.tick, *span(n.cell, n.width), n.tick == t+8))
e.clear(70, 70.1, ('FLK',))

# 8-13 and 19: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((8.5, 9, 12), (8.75, 0, 0), (9.5, 8, 12), (13.5, 1, 0), (19.5, 3, 3)):
    e.line(m, x, m+19/96, y)
# 10: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(10, 0, 10.25, 4)
# 14: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(14+67/96, 9, 14.875, 8)
# 16: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(16+67/96, 0, 16.875, 0)
# 20: bring both hands in from the outer flicks to the narrower chord.
e.line(20+67/96, 0, 20.875, 5)
e.line(20+67/96, 12, 20.875, 8)
save(e, 433, 31)
