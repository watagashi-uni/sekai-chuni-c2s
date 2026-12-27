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

# 27 and 30: hold both lifts up to the next chord.
for m, x, y in ((27.875, 4, 0), (27.875, 8, 11), (30, 4, 0), (30, 8, 7)):
    e.line(m, x, m+0.25, y)
# 41-53: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((41, 11, 11), (45, 0, 0), (49, 0, 0), (53, 11, 12)):
    e.line(m, x, m+0.25, y)
# 42 and 50: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((42.125, 12), (50.125, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 52: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((44.25, 0, 0), (44.75, 11, 11), (52, 11, 12), (52.25, 0, 0), (52.5, 11, 12),
                (52.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(46.625, 0, 46.875, 0)
# 74: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(74.75, 11, 75, 12)
save(e, 413, 30)
