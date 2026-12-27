"""だめにんげんだ! MASTER"""
from song import *

e = start()

# m7: the left staircase taps over a widening overlap. Keep the
# entire moving bar so the right hand can stay on its outer edge.

# m38: the short crossing slide lifts until the tap on the right.
e.line(38.125, 12, 38.5, 12)

# m49: the two outward flicks are zero-length tails at the ends
# of the X. Put their lifts on the crossing slides themselves.
e.air(49.75, 0, 'AUL')
e.air(49.75, 11, 'AUR')

# m58: hold the stationary traces with the left hand while the
# right keeps the beat. There is no up flick here.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(58)]
e.cut(58, 0)
e.cut(59.5, 0)
e.hold(58, 59.5, 0, 4, ex=True)

# m65: two symmetric Xs, like m49. Both hands pass through the
# shared centre trace and lift outwards. Keep the relays one
# step either side of the crossing so neither path steals a node.
for m in (65, 65.5):
    e.drop(m, 0)
    e.clear(m, m + .26, ('FLK',))
    for x, way in ((0, 'AUR'), (11, 'AUL')):
        near = 3 if x == 0 else 8
        e.glide(5, (m, x), (m + 1/16, near), (m + 3/16, 11-near),
                (m + .25, 11-x), ex=True, air=way)

# m72-74: the shaking threads over each X have no head or tail
# in the source. Draw them on the two playable slides, retaining
# the original tick-by-tick changes without extra judgements.
e.c.longs = [l for l in e.c.longs if not (72 <= l.tick/384 < 75 and len(l.points) > 2)]
for l in e.source.longs:
    if 72 <= l.tick/384 < 75 and l.kind == 'SLD' and not l.head and not l.end:
        e.draw(*((t/384, x + w/2) for t, x, w, _ in l.points), color='YEL')

# m76: both hands lift out of the flashing holds for the long
# break. Come down on the full-width gold note together.
for x in (0, 8):
    e.line(76, x, 77.75)

# 3, 4 and 5: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((3.25, 12, 8), (3.75, 12, 8), (4.25, 12, 8), (4.75, 12, 12), (5.25, 0, 4),
                (5.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 16: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(16.375, 0, 16.75, 4)
# 23 and 25: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((23, 0, 0), (25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 37: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(37.5, 0, 37.75, 0)
# 44: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(44.875, 0, 45.125, 0)
# 78, 79 and 80: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((78.25, 12, 9), (79.25, 0, 4), (79.75, 12, 12), (80.25, 0, 3)):
    e.line(m, x, m+0.25, y)
save(e, 482, 30)
