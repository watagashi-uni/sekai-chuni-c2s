"""アクセラレイト APPEND"""
from song import *
e = start()
def way(m, key, *points):
    """The long note at (m, key) goes on from its head by these (measure, cell, width[, shown])."""
    l = e.long(m, key); l.points = [l.points[0], *((e.t(q[0]), *q[1:3], len(q) < 4) for q in points)]
# 9.125-10.4375: the same three patches repeat without another
# attack. Keep them under one hand. Each short return runs straight
# through the centre trace, with visible steps on both outside keys.
assert e.clear(9.125, 10.5, ('FLK',)) == 17
run = [n for n in e.source.notes if e.t(9.125) <= n.tick < e.t(10.5)]
assert all(n.trace and not n.flick for n in run)
e.slide(*((n.tick/384, 6.5 if 6 < n.cell < 8 else round(n.cell), 3,
           not 6 < n.cell < 8) for n in run), ex=True)
# 10.5625: the final three traces travel right across the entire
# field. Swipe once and take the actual full-width up at the end.
e.note(10.5625, 2).flick = 'R'
n = e.note(10.75, 8)
n.kind, n.flick, n.air = 'CHR', '', 'AIR'
# 29, 57: long notes that shake several keys to and fro every few ticks: an effect, kept as PJSK draws it.
# 29.375: a guide that only leads the hand over the three flicks: no line
e.c.crushes = []
# 41: four centre taps each open into three narrowing traces.
# Follow the guide out to the edge without rubbing across the
# next pickup. Keep all four attacks and the fast stairs at 41.5.
for i in range(4):
    m = 41 + i/8
    e.cut(m, 7)
    e.clear(m + 1/32, m + 1/8, ('FLK',))
    e.slide((m, 4, 8), (m + 1/16, 1 if i % 2 else 11, 4),
            (m + 3/32, 0 if i % 2 else 13, 3))
save(e, 583, 32)
