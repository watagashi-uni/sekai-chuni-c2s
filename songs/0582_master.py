"""アンチユー MASTER"""
from song import *
e = start()
from draft import span

e.ground()
e.flow()

# 11, 15, 46 and 50: a gold key at the edge, traces that run
# across the middle in 60 ms, a strip held on the far side for a
# 16th and swiped back to where it came from, its tail wider than
# a hand. The same hand all the way: one SLIDE from the
# key, the direction on its end.
for m, x, y, w in ((11, 11, 4, 5), (11.25, 0, 7, 5), (15, 0, 7, 5), (15.25, 11, 4, 5),
                   (46, 0, 8, 8), (46.25, 8, 0, 8), (50, 8, 0, 8), (50.25, 0, 8, 8)):
    e.cut(m, x+w/2)
    e.clear(m+.005, m+.05, ('FLK',))
    arm = next(l for l in e.c.longs if 0 < l.tick-e.t(m) <= 20)
    arm.points.insert(0, (e.t(m), x, w, True))
    arm.ex = True

# 18-19: a key, three traces to its left in 27 ms and a hold with
# no head of its own there. One press that slides over and stays.
for m in (18.375, 18.625, 18.875, 19.125, 19.375):
    g = next(l for l in e.source.longs if l.kind == 'HLD' and not l.head and 0 < l.tick-e.t(m) <= 12)
    old = next(l for l in e.c.longs if l.kind == 'HLD' and 0 < l.tick-e.t(m) <= 12)
    e.c.longs.remove(old)
    x, w = span(*g.points[0][1:3])
    n = e.note(m, x+w+1)
    e.c.notes.remove(n)
    e.slide((m, n.cell, n.width), (g.tick/384, x, w), (old.last/384, x, w))

# 34: two strips, right hand then left, touching at the corner.
# The first stops a cell short, or they run into one.
arm = e.long(34.5, 13)
arm.points[-1] = (arm.last, 9, 2, True)

# 43: one key over the whole field pulled apart into two strips:
# a half for each hand, as long as they lie on each other.
e.cut(43, 8)
for arm in [l for l in e.c.longs if l.tick == e.t(43)]:
    right = arm.points[-1][1] > 4
    arm.points = [(t, 8 if right else 0, 8, s) if w > 8 else (t, x, w, s) for t, x, w, s in arm.points]
    arm.ex = True

# 4, 17 and 29: both hands up, each down on its next key.
for m, x, m2, y in ((4.75, 13, 5, 12), (4.875, 2, 5.25, 2), (17.5, 2, 18, 2), (17.5, 13, 17.75, 13),
                    (29.75, 2, 30, 2), (29.75, 13, 30, 8)):
    e.line(m, x, m2, y)
save(e, 582, 28)
