"""旅に帰る MASTER"""
from song import *
e = start()
# m1: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the two guides mirror one another from the same
# centre strike. Keep both paths through the outer traces.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(8)]
e.cut(8.53125, 0)
right = e.long(8, 7)
left = [(t, round(16-x-w, 2), w, visible) for t, x, w, visible in right.points]
e.c.longs.append(Long('SLD', left, ex=True))
save(e, 742, 27)
