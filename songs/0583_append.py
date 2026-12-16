"""アクセラレイト APPEND"""
from song import *
e = start()
def way(m, key, *points):
    """The long note at (m, key) goes on from its head by these (measure, cell, width[, shown])."""
    l = e.long(m, key); l.points = [l.points[0], *((e.t(q[0]), *q[1:3], len(q) < 4) for q in points)]
# 29, 57: long notes that shake several keys to and fro every few ticks: an effect, kept as PJSK draws it.
# 29.375: a guide that only leads the hand over the three flicks: no line
e.c.crushes = []
save(e, 583, 32)
