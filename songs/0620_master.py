"""紗痲 MASTER"""
from song import *
from draft import trail
e = start()

# 2, 25, 34-37, 46, 57-61 and 68: moving off the tip can hit the
# repeat 94 ms early. Keep the separate strikes on their original beats.
for m in (2.25, 25.625, 35.5625, 37.625, 57.625, 59.5625, 61.625):
    e.kind(m, 13, 'CHR')
for m in (34.5, 68.5): e.kind(m, 10, 'CHR')
# 46: each wider left sweep can clip the following right tap. Alternate
# hands on the two centre lifts as in the preceding narrower patterns.
for i in range(4): e.kind(46.125 + .1875*i, 8 + i, 'CHR')
e.air(46.75, 7)

# 23: three small inward shifts alongside a left tap. Start on the
# right attack and glide down the guide without rubbing across that tap.
e.clear(23, 23.25, ('FLK',))
e.cut(23, 13)
e.glide(3, (23, 12), (23.0625, 10), (23.125, 8))

# 40-42: follow each tap outward into the trace head. Stop on the
# original edge hold, leaving the tap beside its release independent.
# 43.1875 is a real hold head and still needs a separate press.
for m, x, y in ((40.75, 4, 0), (41.125, 4, 0), (42.125, 8, 12), (42.75, 8, 12)):
    e.cut(m, x)
    l = e.long(m + .0625, y)
    l.kind = 'SLD'
    l.points.insert(0, (e.t(m), x, 4, True))

# 56: a single full-width critical hit starts the hourglass. Outline the
# silent rectangular backdrop, keeping the breathing ribbon as the only
# playable strip. Carry its up flick to the next gold centre note.
e.cut(56, 7)
e.c.longs.remove(next(l for l in e.c.longs if l.tick == e.t(56) and l.kind == 'HLD'))
back = next(l for l in e.source.longs if l.tick == e.t(56) and not l.end)
e.c.crushes.extend(trail(back))
e.long(56, 7).ex = True
e.line(56.25, 7, 56.5, 7)

# 0.25: the opening right arc can also catch the first lift early.
# Keep the 94 ms gap and the original AIR, guarding just its tap.
e.kind(.25, 12, 'CHR')

save(e, 620, 30)
