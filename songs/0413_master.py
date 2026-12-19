"""さよならプリンセス MASTER"""
from song import *

e = start()
# m17.75: all three traces are on the same two keys. Hold
# the gold head to the end of the stationary guide.
# m70.75: the paired ground taps travel left together and
# return on the same guides. Only the final traces flick right.
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in (e.t(17.75), e.t(70.75))]
e.clear(17.75, 18.01)
e.hold(17.75, 18, 7, 2, ex=True)
e.clear(70.75, 71.01)
for x in (5, 12):
    e.glide(4, (70.75, x), (70.875, x-5), (71, x), ex=x == 5, air='AUR')

# m24, 45 and 71-72: leave the short outward brushes as FLKs.
# m48.625 and 56.625: two same-hand flicks 154 ms apart.
# Lift on the second, keeping both ground chords.
# m86.75: two headless short holds start on full-width
# traces. Each needs a gold head, with the last lift intact.
e.long(86.75, 1).ex = True
e.long(86.875, 14).ex = True
# m90.75: a single answer to m70.75. Retain every sample
# along two straight edges and show the sharp turn. Follow
# the final right flick off the tip, beside the left tap.
l = e.long(90.75, 14)
cells = (11, 9.5, 8, 6.5, 5, 6.5, 8, 9.5, 11)
assert len(l.points) == len(cells)
l.points = [(p[0], x, 5, i in (0, 4, 8))
            for i, (p, x) in enumerate(zip(l.points, cells))]
l.air = 'AUR'
save(e, 413, 30)
