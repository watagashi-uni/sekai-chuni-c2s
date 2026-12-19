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

save(e, 482, 30)
