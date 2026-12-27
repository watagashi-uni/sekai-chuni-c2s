"""星を繋ぐ APPEND"""
from song import *
e = start()
# 21.75: one wide critical trace spans the unjudged ends of the
# four converging slides. The same fingers already cover it.
e.cut(21.75, 6)
# 25.375-25.5: two traces travel left between the outer hold ends.
e.note(25 + 5/12, 8, ('FLK',)).flick = 'L'
# 30.375: a guide leads right from the merged ends to a new slide
# via a critical trace. The hand slides onto the new head, so protect it.
e.long(30.5, 9).ex = True
# 33.875, 35.875, 41.875, 42.875: simultaneous swipes go the same
# way. The leading one lands on a hold after two 1/64 steps. Give the
# hold a yellow head and point the trailing FLKs along the same path.
for m, key, way in ((33, 0, 'L'), (35, 12, 'R'), (41, 0, 'L'), (42, 12, 'R')):
    e.long(m + .90625, key).ex = True
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m + .890625) <= n.tick <= e.t(m + .90625):
            n.flick = way
# 46.875-50: keep the wide taps over the swelling arc. The opposite
# hand can strike the keys that extend past its edge.
# 59.375: the right guide continues the slide directly into four
# traces 1/32 apart. Follow them from the tail without another press.
l = e.long(59.375, 13, end=True)
sweep = e.long(59.40625, 12)
l.points.append((*sweep.points[0][:3], False))
l.points.extend(sweep.points[1:])
e.c.longs.remove(sweep)

# 45: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(45.375, 8, 45.75, 7)
# 46-50: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((46.375, 13, 12), (47.375, 0, 0), (48.375, 13, 12), (49.375, 0, 0), (50.375, 13, 12)):
    e.line(m, x, m+0.25, y)
save(e, 375, 28)
