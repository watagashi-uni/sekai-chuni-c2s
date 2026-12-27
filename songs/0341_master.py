"""難聴系男子が倒せない MASTER"""
from song import *

e = start()
# m32.375 and 36.875: the paired guides on each hold draw a
# question mark. Draw its hook and dot once on the held keys.
question = [arc(0, .75, 8/3, .25, 1, -.34, 12)
            + [(.55, .46), (.15, .40), (0, .33), (0, .25)],
            arc(0, .08, .42, .065, 0, 2, 10)]
for m, x in ((32.375, 16/3), (36.875, 32/3)):
    write(e, m + 8/384, 64/384, question, x)

# m39: gold taps start two crossing guides. The traces between
# them stay on the ground, with wide flashes between samples.
# Pass through two steps per hand, lifting outwards only on the
# actual trace flicks at the far ends.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(39)]
e.clear(39, 39.51)
for a, b, air in ((0, 3, 'AUR'), (11, 8, 'AUL')):
    e.glide(5, (39, a), (39.125, b), (39.375, 11-b),
            (39.5, 11-a), ex=True, air=air)

# m64 and 72: each hand taps outside, brushes one trace
# inwards and picks up the short slide just 50 ms later.
# Give the pickup a gold head and follow its original turn.
for m, first in ((64, 'RL'), (72, 'LR')):
    for i, way in enumerate(first * 2):
        t = m + i/4
        e.note(t + 1/32, 5 if way == 'R' else 10).flick = way
        e.long(t + 1/16, 7).ex = True

# m81.875 and 83.625: the right hand lifts again 200 ms later.
# Keep the later lift and the preceding ground hit in each pair.

# 15: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(15.375, 12, 15.5625, 11)
# 43-54: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((43.25, 11, 11), (46.25, 0, 3), (46.5, 11, 9), (46.75, 0, 0), (47, 11, 12),
                (47.25, 0, 0), (51.25, 0, 0), (54.25, 11, 9)):
    e.line(m, x, m+0.25, y)
# 43 and 51: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((43.5, 0, 5), (51.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 54 and 55: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((54.5, 0, 3), (54.75, 11, 12), (55, 0, 0), (55.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 83: carry the paired flicks over the gap to the two new heads.
e.line(83.75, 0, 84, 0)
e.line(83.75, 8, 84, 8)
save(e, 341, 30)
