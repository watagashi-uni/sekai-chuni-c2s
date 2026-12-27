"""一千光年 MASTER"""
from song import *

e = start()
# m7-9: left stays on the opening strip. Right follows the
# same slow diagonal six times, with an extra return at m8.5.
# Keep each real tap and its 156 ms rest before the next head.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(8.5)]
e.clear(7, 9.75, keys=(6, 16))
for m in (7, 7.375, 7.75, 8.125, 8.5, 9, 9.375):
    nodes = [(m, 12), (m + .125, 9), (m + .25, 7)]
    if m == 8.5:
        nodes.append((m + .375, 9))
    e.glide(4, *nodes)

# m11: both guides head right. At m42.5 swipe directly off
# the common tips into the gold hold. The m43 and m45 answers
# start on opposite edges. m47 splits one head in two, with
# the unjudged branch gold. Swipe to the right off the left tip.
e.long(42.5625, 13).ex = True
right, = (l for l in e.c.longs if l.tick == e.t(47) and l.air == 'AUR')
right.ex = True
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if n.tick // 384 in (11, 42, 43, 47):
        n.flick = 'R'
    if n.tick // 384 == 45:
        n.flick = 'L'

# m54-65: each pair of traces is a 39 ms sweep from the
# preceding gold hit. Follow the pair past the middle.
for m, directions in ((54.875, 'RLRL'), (58.875, 'RLLRLR'), (62.875, 'LRRLRL')):
    for i, way in enumerate(directions):
        t = e.t(m + i/2)
        for n in e.c.notes:
            if n.kind == 'FLK' and n.tick in (t + 6, t + 12):
                n.flick = way

# m71/72: both joins have an unjudged tail and no new slide
# head. Keep the gold hits on the incoming hand's side, just
# clear of the step that carries the outgoing fingers through.
e.place(71, 6, 4, 2)
e.place(72, 8, 10, 2)
# m79-81 and 87-89: here the strip itself is continuous.
# Keep the six real gold taps over it for the hand exchanges.
# m89.875: the four traces after the release sweep right
# in 78 ms. Keep the flicks separate as in the APPEND answer.
e.swipe(89 + 57/64, 4, 'R')

# 10, 52, 54, 70 and 71: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((10.875, 0, 0), (52.375, 12, 12), (54.375, 0, 0), (70.75, 0, 4), (71.75, 12, 10)):
    e.line(m, x, m+0.25, y)
# 34, 44 and 46: hold both lifts up to the next chord.
for m, x, y in ((34.875, 0, 0), (34.875, 11, 7), (44.25, 0, 0), (44.25, 12, 12), (46.25, 0, 0),
                (46.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 52 and 54: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((52, 9, 8), (54, 0, 4)):
    e.line(m, x, m+0.25, y)
# 74 and 76: alternate the releases, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((74.25, 0, 0), (76.25, 8, 9)):
    e.line(m, x, m+0.25, y)

# 45.875: the second left brush ends on all six keys of the new tap.
# Mark that repeat in gold.
e.kind(45.875, 5, 'CHR')
save(e, 439, 30)
