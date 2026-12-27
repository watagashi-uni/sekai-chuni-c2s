"""幾望の月 MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 11 and 42: replace the rounded trace tiles with straight
# equal-width sides. Show each corner and the final left up.
for m, x in ((11.5, 0), (11.75, 13), (41.75, 0)):
    e.drop(m, x)
e.slide((11.5, 0, 3), (11.625, 5, 3), (11.75, 0, 3))
e.slide((11.75, 13, 3), (11.875, 8, 3), (11.9375, 11, 2))
e.slide((41.75, 0, 3), (42, 11, 3), (42.25, 0, 3), ex=True, air='AUL')

# 32 and 36: both hands rise and take the two outer starts.
# Each later pair of traces creeps three panels, next to
# the other held arm, with a new tap on that side afterward.
for m, x in ((32.5, 0), (36.5, 12)):
    e.long(m+.25, x).ex = True
    for y in (0, 12):
        e.line(m, y, m+.25, y)
for m, x, step, y in ((33.375, 3, 1, 0), (50.375, 9, 11, 12)):
    e.cut(m, x)
    e.clear(m, m+.13, ('FLK',))
    e.glide(4, (m, x), (m+.0625, step), (m+.125, y))

# 41.125: the isolated left sweep has no adjacent tap. Keep
# the four flicks and carry the motion through the last key.
# 43-44: stay over the left two columns as the other hand
# moves. Keep the mild back-and-forth at its original pace.
e.clear(43.875, 45, ('FLK',))
e.slide(*((43.875+i/4, 3 if i%2 == 0 else 0, 2 if i%2 == 0 else 3)
          for i in range(5)), ex=True)

# 46-47: run the three turns into the trace head of the
# final bend without lifting or starting a fresh note.
e.cut(46.75, 13)
arm = e.long(47.5625, 11)
arm.points[:0] = [(e.t(m), x, 3, True) for m, x in
                  ((46.75, 13), (47, 3), (47.1875, 11), (47.375, 3))]

# 49 and 53: land on the first trace, take the fast turn
# and follow the original curve back. Keep the other tap.
for m, x, y, z, tap in ((49.75, 5, 3, 0, 12), (53.75, 7, 9, 12, 0)):
    e.kind(m-.25, tap, 'CHR')
    e.clear(m, m+.03, ('FLK',))
    arm = e.long(m+1/32, z)
    arm.points[:0] = [(e.t(m), x, 4, True), (e.t(m)+6, y, 4, False)]
    arm.ex = True
    e.line(m-.25, tap, m, tap)
    e.line(m-.25, 7 if tap else 5, m, x)

# 67-68: all three widening four-hit runs have 217 ms per
# accent. The outer hand can lift on the entire phrase.
for m, way, xs in ((67.0625, 'AUR', (12, 9, 7)), (67.6875, 'AUL', (0, 0, 0)),
                   (68.3125, 'AUR', (12, 9, 7))):
    for i, x in enumerate(xs):
        e.air(m+i/8, x, way)

# 34 and 51: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((34.75, 12, 11), (51.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 55: carry the right flick straight up to the next tap.
e.line(55, 8, 55.25, 11)
save(e, 456, 29)
