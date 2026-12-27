"""キャットフード MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# Eight times a key is dragged over one trace, 0.02 s on, to the trace
# head of a long note that swings back: one SLIDE from the key, with a
# visible step where it turns.
for m, x, y in ((37.875, 5, 0), (39.875, 0, 4), (45.875, 7, 12), (47.875, 11, 7),
                (64.875, 12, 9), (68.875, 0, 3), (72, 0, 3), (72.875, 0, 4)):
    n, arm = e.note(m, x), e.long(m+1/32, y)
    e.clear(m+1/64, m+1/64+1/384, ('FLK', 'CHR', 'TAP'))
    e.c.notes.remove(n)
    arm.kind, arm.ex = 'SLD', n.kind == 'CHR'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 23 and 25: a wide strip ends at one side and three wide traces 0.02 s
# apart throw it back to the other. The first only beside the tail.
for m, x, w, way in ((23, 5, 3, 'L'), (25, 8, 3, 'R')):
    first = min((n for n in e.c.notes if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+1/64)), key=lambda n: n.tick)
    first.cell, first.width = x, w
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m+.1): n.flick = way

# 35: five traces over the whole field in 0.17 s, one way.
e.drop(35.25, 0)
for i, (x, w) in enumerate(((0, 5), (3, 5), (5, 6), (8, 5), (11, 5))): e.add('FLK', 35.25+i/32, x, w, flick='R')

# 61: the left arm goes on along a guide to the right edge and back,
# 0.09 s from trace to trace, while the right hand is up from its flick
# and comes down on the next strip.
e.clear(61.5+1/384, 62.001, ('FLK',))
e.long(61.5, 0, end=True).points += [(e.t(61.5+i/16), x, w, True) for i, (x, w) in enumerate(
    ((3, 5), (5, 6), (8, 5), (11, 5), (8, 5), (5, 6), (3, 5), (0, 5)), 1)]
e.line(61.5, 11, 62, 7)
e.long(62, 7).ex = True

# 82: left, left, then right, right. The first of the second pair had
# lost its flick.
e.air(82.375, 5, 'AUR')

# 13, 15, 17: both strips end in a flick and the next key is a pair a
# beat later. 60: the full-width key before the break stays up.
for m, x, y, a, b in ((13, 0, 9, 0, 9), (15, 0, 7, 4, 12), (17, 4, 11, 0, 9)):
    e.line(m, x, m+.25, a)
    e.line(m, y, m+.25, b)
e.line(60, 7, 60.5)

# 1: hold both flicks through the rest. Only the side with a new hit
# needs to land.
for m, x, y in ((1, 0, None), (1, 11, 8), (1.875, 0, 5), (1.875, 11, None)):
    e.line(m, x, m+0.25, y)
# 6 and 11: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((6.5, 12, 12), (11.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 26 and 70: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((26.75, 11, 12), (70.875, 3, 4)):
    e.line(m, x, m+0.25, y)
# 53: carry the left flick straight up to the next hold.
e.line(53, 0, 53.25, 0)
# 64 and 68: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x in ((64.375, 4), (64.625, 12), (68.375, 8), (68.625, 0)):
    e.line(m, x, m+0.25, x)
# 80: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(80.375, 11, 80.625, 8)

# 27: the left slide flicks out as the right lands. Swap on the next
# chord. At 36.125 alternate from the release through the three
# widening taps, 345 ms per hand.
for m, x, way in ((27, 5, 'AUL'), (36.125, 4, 'AIR'), (36.25, 3, 'AIR'), (36.375, 1, 'AIR')):
    e.air(m, x, way)
# 8.125: as at 36, alternate from the narrow release to the full-width
# tap. The hand on the slide gets 345 ms for its next lift.
e.air(8.125, 5)
e.air(8.25, 3)
save(e, 530, 28)
