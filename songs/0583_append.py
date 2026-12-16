"""アクセラレイト APPEND"""
from song import *
e = start()
def way(m, key, *points):
    """The long note at (m, key) goes on from its head by these (measure, cell, width[, shown])."""
    l = e.long(m, key); l.points = [l.points[0], *((e.t(q[0]), *q[1:3], len(q) < 4) for q in points)]
# 29, 57: long notes that shake several keys to and fro every few ticks, an effect nobody can
# follow: the way they go on the whole, with the heads, ends and AIRs they have.
way(29, 4, (29.375, 6, 5))
way(29.5, 0, (29.617, 11, 5, 0), (30, 11, 5, 0), (30.125, 0, 5))
way(29.75, 0, (29.867, 8, 5, 0), (29.995, 8, 5, 0), (30, 0, 16))
for key in (0, 12): l = e.long(57, key); l.points = [q for q in l.points if not 0 < q[0] - l.tick < 16]
# 29.375: a guide that only leads the hand over the three flicks: no line
e.c.crushes = []
save(e, 583, 32)
