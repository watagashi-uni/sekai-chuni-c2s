"""ぼくのかみさま MASTER"""
from song import *
e = start()
from draft import path
e.ground()
e.flow()
D = 3/384

# 38-49: a trace 13 ms after a tail, two lanes on, is a brush out of
# it. Only the keys beside the tail, the way the hand goes: outwards
# from the middle, inwards from the edge.
for m, x, w, way in ((38.25, 3, 2, 'L'), (38.75, 11, 2, 'R'), (39.25, 3, 2, 'L'), (42.25, 11, 2, 'R'),
                     (42.75, 3, 2, 'L'), (44.25, 11, 2, 'R'), (44.75, 9, 3, 'L'), (45.25, 4, 3, 'R'),
                     (48.25, 3, 2, 'L'), (48.75, 4, 3, 'R'), (49.25, 9, 3, 'L')):
    e.clear(m+D, m+D+1/384, ('FLK',))
    e.add('FLK', m+D, x, w, flick=way)

# 46-47 and 50-51: there the trace is the head of a hold, two lanes
# back from the tail. The same hand springs back and stays: one strip.
for m, x, y in ((46.25, 7, 9), (46.75, 0, 3), (47.25, 7, 9), (50.25, 5, 3), (50.75, 12, 9), (51.25, 5, 3)):
    arm = e.carry(m, x, (m+D, y, 4))
    arm.points = [(t, c, w, v and t != e.t(m+D)) for t, c, w, v in arm.points]

# 57: a heart in the held key, four unjudged slides. The draft drew the
# middle of each; this is its outline.
e.c.crushes = [p for p in e.c.crushes if not e.t(57.5) < p.tick < e.t(57.75)]
low, high = ([path(l) for l in e.source.longs if l.kind == 'SLD' and not l.head and abs(l.tick-e.t(m)) <= 1] for m in (57.5625, 57.625))
for a, b in zip(sorted(low, key=lambda p: p[-1][1]), sorted(high, key=lambda p: p[0][1])):
    left = a[-1][1] < 5
    edge = lambda p, right: [(t/384, x+w*right) for t, x, w, _ in p]
    e.draw(*edge(a, not left), *edge(b, not left), *reversed(edge(b, left)), color='BLK')
e.draw((57.5625, 4), (57.5625, 7), color='BLK')

# Lifts into a rest, down on the next key: the pairs at the end of the
# first and the third phrase, the crossing at 43, and at 52-53 the
# hand that let go of the strip in the middle, then both.
for m, x, m2, y in ((5.5, 0, 5.75, 5), (5.5, 7, 5.75, 12), (9.5, 5, 9.75, 0), (9.5, 12, 9.75, 7),
                    (43.5, 0, 43.875, 4), (43.5, 12, 43.75, 8), (52.25, 0, 52.5, 0), (52.75, 11, 53, 11),
                    (53.5, 0, 53.75, 3), (53.5, 11, 53.75, 8)):
    e.line(m, x, m2, y)
for m, x in ((52.5, 0), (53, 11), (53.75, 3), (53.75, 8)): e.long(m, x).ex = True

# 29 and 30: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.75, 0, 0), (30.75, 7, 12)):
    e.line(m, x, m+0.25, y)
# 30-31 and 62-69: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((30.25, 4, 0), (31.25, 7, 12), (62.25, 11, 12), (64.25, 0, 0), (67.25, 11, 12),
                (69.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 46 and 50: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((46, 0), (50, 12)):
    e.line(m, x, m+0.25, x)
# 62-68: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((62.75, 11, 12), (63.75, 11, 12), (64.75, 0, 0), (65.75, 0, 0), (66.75, 11, 12),
                (67.75, 11, 12), (68.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 548, 28)
