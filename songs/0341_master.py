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
save(e, 341, 30)
