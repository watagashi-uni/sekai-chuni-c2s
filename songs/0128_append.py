"""Brand New Day APPEND"""
from song import *
e = start()
# 0: traces along guides from hits that are not flicked: the hand swipes over the floor, no AIR line
# and the traces 0.05 s apart are dense: a SLIDE for each, from its hit (the draft ran the two into one).
e.c.lines = []
e.c.longs = [l for l in e.c.longs if l.tick != 0]
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(.25) and n.cell >= 7)]
for m, head, cells, end in ((0, 11, (9, 8, 7, 5, 4), 3), (.25, 8, (7, 5, 4, 3, 1), 0)):
    e.slide((m, head, 5), *((m + (i + 1) / 24, cell, 5, False) for i, cell in enumerate(cells)), (m + .25, end, 5))
# 39.25 (the arrow at its end), 40, 80 (shaking over half the field), 98.6 (the four slides jump aside):
# effects, kept as PJSK draws them.
# 52, 92: four chords of flicks 0.22 s apart, both hands in each: up with the last
for n in e.c.notes:
    if e.t(52) <= n.tick < e.t(52.4) or e.t(92) <= n.tick < e.t(92.4): n.air = ''
# 65.75-67: narrow traces a lane or two apart along guides, 0.08 s a step, while the other hand plays:
# the hand stays down and goes with them, a SLIDE with a node for each
for points, air in ((((65.75, 5, 3), (65.8125, 4, 3), (65.875, 3, 3), (65.9375, 1, 3), (66, 0, 4)), 'AIR'),
                    (((66, 5, 4), (66.0625, 8, 3), (66.125, 9, 3), (66.1875, 11, 3), (66.25, 12, 4), (66.3125, 11, 3), (66.375, 9, 3), (66.4375, 8, 3), (66.5, 5, 4)), ''),
                    (((66.75, 7, 4), (66.8125, 8, 4), (66.875, 9, 4), (66.9375, 11, 4), (67, 12, 4)), '')):
    e.cut(points[0][0], points[0][1]+1)
    for m, cell, w in points[1:]: e.c.notes.remove(e.note(m, cell+w//2, ('FLK',)))
    e.slide(*points, ex=points[0][0] == 66, air=air)
save(e, 128, 35)
