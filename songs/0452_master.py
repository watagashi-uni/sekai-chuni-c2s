"""サイバーパンクデッドボーイ MASTER"""
from song import *

e = start()

# m21/24: follow the ordinary taps on the keys. Each hand
# takes a turn sliding in, then pausing in the middle in m24.
e.c.lines.clear()
for m, x, mid, end in ((21, 0, 5, 8), (21.3125, 12, 7, 4)):
    e.cut(m, x)
    e.cut(m + 3/16, end)
    e.glide(4, (m, x), (m + 2/16, mid), (m + 3/16, end))
e.drop(24.4375, 5)
e.clear(24.125, 24.5)
for m, x in ((24.125, 0), (24.3125, 11)):
    e.glide(5, (m, x), (m + 2/16, 5), (m + 3/16, 5))

# m35: the left tap covers all 23 traces on the edge. No rubbing.
e.clear(35, 38, keys=(0, 3))
e.hold(35, 37.875, 0, 3)

# m39: cross in front of the existing right slide along the
# diagonal guide. It starts on a trace, not an up flick.
e.cut(39.5, 0)
e.cut(39.75, 11)
e.glide(5, (39.5, 0), (39.625, 5), (39.75, 11), ex=True)

# m58-66: stay put on the outside, even through the fast burst
# on the right in m65. All four strings start on a trace.
e.drop(65.375, 12)
for m, end, x in ((58, 59.75, 0), (60, 61.75, 0), (62, 63.75, 12), (64, 66, 12)):
    e.clear(m + .25, end + .01, keys=(x, x+4))
    e.hold(m + .25, end, x, 4, ex=True)

# m66-72: the same hand now follows the sawtooth on the floor.
# Keep each point on the eighth note and leave the other hand free.
for g in e.source.longs:
    if g.kind == 'GUIDE' and 66 <= g.tick/384 < 73 and len(g.points) >= 6:
        e.cut(g.tick/384, round(g.points[0][1]))
        e.cut(g.last/384, round(g.points[-1][1]))
        e.glide(4, *((t/384, round(x)) for t, x, _, _ in g.points), ex=True)

# 30.5: sustain both narrow ups. Each comes down on its
# own half of the chord as the next phrase starts.
for x in (0, 13): e.line(30.5, x, 31, x)
# 38 and 40: sustain the up flicks into the long rests.
# 74: the right hand stays up until the left slide turns back.
for m, x, end in ((38.375, 12, 39), (40.375, 5, 41), (40.375, 12, 41),
                  (74.9375, 11, 75.5)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end)

# 5-11: hold both flicks up to the next chord.
for m in (5, 7, 9, 11):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 12, m+0.25, 12)
# 8 and 48: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((8.625, 8), (48.5, 4)):
    e.line(m, x, m+0.1875, x)
# 41 and 64: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (41.25, 64.875):
    e.line(m, 0, m+0.25, 0)
# 58: open out from the paired flicks to the next chord.
e.line(58, 0, 58.25, 0)
e.line(58, 8, 58.25, 12)
# 68, 70 and 72: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((68, 0, 0), (68, 11, 11), (70, 0, 0), (70, 11, 12), (72, 0, 0), (72, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 452, 30)
