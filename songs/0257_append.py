"""てらてら APPEND"""
from song import *
e = start()
# 21, 23: a pair of slides that change places every 1/32: an effect, kept as PJSK draws it.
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

# 9-16 and 99-101: hold both flicks through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((9.875, 1, 4), (9.875, 9, None), (11.875, 3, None), (11.875, 8, 8), (13.875, 1, 4),
                (13.875, 9, None), (16.5, 0, None), (16.5, 9, 8), (99.375, 0, None), (99.375, 11, 8),
                (101.375, 0, 0), (101.375, 11, None)):
    e.line(m, x, m+0.25, y)
# 15-16 and 54-64: hold both lifts up to the next chord.
for m, x, y in ((15, 0, 3), (15, 11, 9), (16.125, 1, 4), (16.125, 9, 8), (54.875, 0, 4),
                (54.875, 11, 8), (58, 4, 0), (58, 9, 12), (61.375, 0, 4), (61.375, 11, 8),
                (64.375, 5, 4), (64.375, 8, 8)):
    e.line(m, x, m+0.25, y)
# 72: sustain the central flick over the rest and land on the tap.
e.line(72.375, 5, 72.625, 5)
save(e, 257, 31)
