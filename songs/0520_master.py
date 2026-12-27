"""透明エレジー MASTER"""
from song import *
from draft import trail

e = start()

# m17-24: each outer tap stays down through the two traces,
# then both hands lift on the beat. No lift at the start.
e.c.lines.clear()
for m, x in ((17, 0), (19, 12), (21, 0), (23, 12)):
    e.cut(m, x)
    e.cut(m+1, x)
    e.hold(m, m+1, x, 4, air='AIR')

# m48/88: brush straight back off the tip in 34 ms. Keep
# the first trace in each sweep as well as the final pair.
e.add('FLK', 48 + 88/384, 5, 8, flick='L')
e.add('FLK', 88 + 88/384, 3, 8, flick='R')

# m72: both hands brush outwards into the short holds, then
# back towards the centre. Protect both moving landings.
for x, way in ((1, 'R'), (11, 'L')):
    e.long(72 + 2/64, x).ex = True
    for n in e.c.notes:
        if e.t(72.5) < n.tick < e.t(72.6) and (n.cell < 8) == (x == 1):
            n.flick = way

# m80/81: the tip lifts through the rest. Take the right
# curve from the shared key. The left copy carries neither
# a head nor an end, so draw its two gold edges instead.
e.line(80, 8, 81)
e.c.longs = [l for l in e.c.longs if l.tick != e.t(81) or l.air]
e.long(81, 8).ex = True
arc_left = next(l for l in e.source.longs if l.tick == e.t(81) and not l.head)
e.c.crushes.extend(trail(arc_left, color='YEL'))

# m98: keep all three real alternating hold attacks. The
# right tap takes the first trace, and the right hold stays
# down for the final up trace. No rubbing on a held hand.
e.c.crushes = [z for z in e.c.crushes if z.tick//384 != 98]
e.cut(98, 11)
e.cut(98.25, 8)
e.slide((98, 11, 5), (98.25, 8, 8))
e.cut(99, 8)
e.drop(98.5, 8)
e.hold(98.5, 99, 8, 8, air='AIR')

# m108: finish on the six unstruck alternating traces. Follow
# them in one zigzag, keeping each of the four turns visible.
e.clear(108.25, 109, ('FLK',))
e.glide(3, *((108.25 + i/8, 5 if i%2 else 8) for i in range(6)), ex=True)

# 9, 82 and 90: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((9, 0), (82, 11), (90, 0)):
    e.line(m, x, m+0.25, x)
# 20, 55 and 95: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((20, 12, 9), (55, 0, 0), (55.5, 11, 11), (95, 11, 11), (95.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 26, 28 and 32: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((26, 0, None), (26, 11, 8), (28, 0, 3), (28, 13, None), (32, 0, 4), (32, 12, None)):
    e.line(m, x, m+0.25, y)
# 27 and 29: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((27, 0, 3), (29, 11, 11)):
    e.line(m, x, m+0.375, y)
# 30: bring both hands in from the outer lifts to the narrower chord.
e.line(30, 0, 30.375, 4)
e.line(30, 11, 30.375, 9)
# 54: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((54, 0), (54.25, 11)):
    e.line(m, x, m+0.25, x)
save(e, 520, 30)
