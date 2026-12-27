"""フュージョン MASTER"""
from song import *
from draft import trail
e = start()
# 0 and 34: one gold strike opens both branches. At 21
# the outer gold hits drive the four strokes beside the
# centre hold. Keep all four crossings.
for m in (.25, 34):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m): l.ex = True
for i, x in enumerate((0, 12, 0, 12)):
    m = 21 + i/4
    e.cut(m, x)
    e.long(m, x).ex = True
# 0 and 51: land the real lifts on the next accents.
for k in (3, 12): e.line(.625, k, .875, k)

# 20 and 22: one hand continues from a tip, the other
# strikes beside it. Both travel left through a trace into
# the held positions. Keep the different lifts at the ends.
for m, released, strike, pickup, follow in (
        (20.25, 12, 5, 0, 7), (22.25, 5, 12, 7, 0)):
    tail = e.long(m, released, end=True)
    a = e.long(m + 1/32, follow)
    b = e.long(m + 1/32, pickup)
    n = e.note(m, strike)
    b.kind = 'SLD'
    b.points.insert(0, (n.tick, n.cell, n.width, True))
    tail.points += a.points
    tail.air = a.air
    e.c.longs.remove(a)
    e.c.notes.remove(n)
    e.clear(m + 1/64, m + 1/32, ('FLK',))
# 24: keep the centre taps beside the alternating wide strips.
# 26: each gold pickup flicks straight outward, with no new hit.
for m, x, way in ((26 + 1/64, 1, 'L'), (26.25 + 1/64, 10, 'R')):
    n = e.note(m, x)
    n.kind, n.flick = 'FLK', way

# 35 and 82: neither flash has a head, step or release
# judgement. Draw the two shakes and the small inner flares
# over the actual floor notes without extra held fingers.
for g in e.source.longs:
    if g.kind != 'SLD' or g.tick/384 not in (35.375, 35.625, 82.5 + 1/64): continue
    if g.tick < e.t(36): e.drop(g.tick/384, 1)
    e.c.crushes.extend(trail(g))

# 42 and 83-85: keep the quick inward brushes and correct
# their direction, including the first flick by the edge.
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if n.tick // 384 in (42, 84): n.flick = 'L'
    if n.tick // 384 in (83, 85): n.flick = 'R'

# 51, 53, 55 and 57: the ordinary pickup and gold hit
# supply the missing heads. At 53 the unjudged duplicate
# runs exactly over the strip after they meet. Keep the
# original trail on that side and its separate gold hit.
for m, x, y in ((51.25, 3, 11), (53.25, 0, None), (55.25, 3, 11), (57.25, 0, 8)):
    e.cut(m, x)
    if y is not None:
        e.cut(m, y)
        e.long(m, y).ex = True
e.line(51, 12, 51.25, 12)

# 3 and 7: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((3.75, 0), (7.75, 11)):
    e.line(m, x, m+0.25, x)
# 18: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(18.375, 0, 18.625)
e.line(18.375, 12, 18.625, 8)
# 23: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((23, 0), (23.5, 11)):
    e.line(m, x, m+0.25, x)
# 31, 32, 41 and 78: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((31.75, 8, 11), (32.75, 3, 0), (41.5, 8, 11), (78, 0, 0), (78.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(46.75, 0, 47, 0)
# 59 and 61: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((59, 12, 8), (61, 0, 3)):
    e.line(m, x, m+0.25, y)
# 79: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(79, 11, 79.375, 11)
save(e, 555, 30)
