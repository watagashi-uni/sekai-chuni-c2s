"""てらてら APPEND"""
from song import *
e = start()
# 21, 23: a pair of slides that change places every 1/32, an effect: the two held still side by side.
for m, cell in ((21, 0), (23, 8)):
    for key in (cell, cell + 4): e.drop(m, key); e.hold(m, m + .25, key, 4)
# 42-51.75: each hand's slide has a second one on it, with no head, a key or so further in: one slide a hand.
for m in (42, 43.75, 50, 51.75):
    for key in (3, 12): e.drop(m + 93/384, key, end=True)
# 89.75: the same with two heads that overlap: one slide over the keys of both.
for key in (3, 12):
    a, b = [l for l in e.c.longs if abs(l.tick - e.t(89.75)) < 2 and l.points[0][1] <= key < sum(l.points[0][1:3])]
    if a.air: a, b = b, a
    ends = [(min(p[1], q[1]), max(sum(p[1:3]), sum(q[1:3]))) for p, q in ((a.points[0], b.points[0]), (a.points[-1], b.points[-1]))]
    e.c.longs.remove(a)
    b.points = [(e.t(89.75), ends[0][0], ends[0][1] - ends[0][0], True)] + b.points[1:-1] + [(b.last, ends[1][0], ends[1][1] - ends[1][0], True)]
    b.ex = True
# 103.375-104: a trace just after a flick to its side: the rest of that swipe, not a key to strike.
for t, key, way in ((150, 2, 'L'), (246, 13, 'R'), (342, 3, 'L'), (390, 12, 'R')):
    n = e.note(103 + t/384, key); n.kind, n.flick = 'FLK', way
save(e, 257, 31)
