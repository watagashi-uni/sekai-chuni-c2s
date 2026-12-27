"""RAD DOGS APPEND"""
from song import *
from draft import path
e = start()
# 41.78: both hands swipe in to the trace hold, then out.
e.flow(41.75, 41.78125)
e.long(41.78125, 8).ex = True
# 57.75-59.5: a slide that shakes a key and a half to either side every 1/32, under six little stairs of
# critical traces: an effect, kept as PJSK draws it; the traces on it are its nodes.
# The end: narrow traces on a guide that creeps from edge to edge, a key every 0.2 to 1 s: the hand stays on it.
way = [(119, 0), (179, 0), (227, 1), (275, 2), (323, 4), (371, 5), (419, 7), (503, 8), (615, 9), (783, 11), (975, 12), (1205, 13)]
for t, cell in way: e.cut(74 + (t + 1) / 384, cell + 1)
# 74-77: the traces pause on the left, cross the centre, then slow
# down. Keep the irregular beats and ease the pace between them.
cells = (0, 0, 1, 2, 3, 5, 7, 9, 10, 11, 12, 13)
e.glide(3, *((74 + (t + 1)/384, x) for (t, _), x in zip(way, cells, strict=True)), ex=True)
# 74.094-77.141: both guides leave the last tap on the right. Follow
# their common curve into the first trace. The left hand can stay on
# the stationary branch as the right retraces the field. Release both
# on the two outer dots before the speed change.
start_m, fork, end = 74.09375, 74.3125, 77.140625
guide = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(start_m))
right = e.long(fork, 0)
right.points[:0] = [p for p in path(guide) if p[0] < e.t(fork)]
right.ex = e.note(start_m, 13).kind == 'CHR'
e.cut(start_m, 13)
e.cut(end, 0)
e.hold(fork, end, 0, 3, ex=True)

# 8: alternate the flicks, starting on the right. Leave the offbeats to
# the opposite hand.
for m, x, y in ((8, 11, 9), (8.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 32: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((32.25, 11, 11), (32.75, 0, 1)):
    e.line(m, x, m+0.1875, y)
# 48: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(48.75, 0, 48.9375, 4)

# 71.75: both triples start on the outer hit and move inwards. The
# first arrives from the left, the answer from the right.
e.flicks(71.75 + 1/48, 1/48, 'RRR')
e.flicks(71.875 + 1/48, 1/48, 'LLL')
save(e, 101, 32)
