"""きょうもハレバレ MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 5 and 59: both of the second pair of swelling strips are
# flicked up, as the first pair is; the hands lift as one.
e.long(5.875, 9, end=True).air = 'AIR'
e.long(59.875, 4, end=True).air = 'AIR'

# 7 and 61: from two taps in the middle three gold and three
# plain traces fan out 0.03 s apart. All of it is one swipe a hand.
for m in (7.5, 7.75, 61.5, 61.75):
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(m+1/16) and n.kind == 'TAP': n.kind, n.flick = 'FLK', 'R'

# 54-55: a tap, one trace on the way and the trace head of the
# strip lie in one line. The finger that taps goes on into the arc.
for m, xs in ((54, (0, 5)), (54.5, (7, 12)), (55, (0, 12))):
    e.clear(m+1/64, m+1/32, ('FLK',))
    for x, way in zip(xs, (1, 1) if m == 54 else (-1, -1) if m == 54.5 else (1, -1)):
        n = e.note(m, x)
        e.c.notes.remove(n)
        arm = min((l for l in e.c.longs if l.tick == e.t(m+1/32)), key=lambda l: abs(l.points[0][1]-n.cell-3*way))
        arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 3 and 57: two pairs of flicks a beat apart, 49: a pair of lifts
# and the next pair of taps. Nothing between them.
for m, x, y, a, b in ((3.5, 5, 11, 0, 5), (57.5, 5, 9, 0, 7), (49.5, 0, 8, 3, 11)):
    air = [e.any(m+.25, k)[4].air for k in (a, b)]
    e.line(m, x, m+.25, a)
    e.line(m, y, m+.25, b)
    assert [e.any(m+.25, k)[4].air for k in (a, b)] == air

# 9 and 35: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((9.5, 11, 12), (35.75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 32: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(32.25, 12, 32.4375, 9)
# 40, 44 and 45: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((40.75, 9, 7), (44.25, 0, 1), (45.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 48: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(48.75, 5, 48.9375)
e.line(48.75, 13, 48.9375, 12)
# 50: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(50.75, 5, 51)
e.line(50.75, 13, 51, 9)
# 52 and 53: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((52.25, 12, 12), (52.75, 0, 0), (53.25, 11, 12)):
    e.line(m, x, m+0.1875, y)
save(e, 493, 28)
