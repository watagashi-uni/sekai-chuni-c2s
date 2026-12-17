"""0.0000034 APPEND"""
from song import *
e = start()
# 0-3.375, 102-105.5: slides that shake a lane to and fro every 1/96 or 1/64 under guides that show their
# shape: effects, kept as PJSK draws them.
# 39: the slide that ends at 39 goes on, headless in PJSK, from the same place a tick later, shaking
# to the flick up at 39.75. One slide, the join a visible node (a head struck a tick after letting go
# of the same keys is not playable); the shaking part as PJSK draws it.
l, rest = e.long(38.25, 8), e.long(39.0026, 8)
e.c.longs.remove(rest); l.points += rest.points; l.air = rest.air or 'AIR'; l.kind = 'SLD'
# 94.5: a critical tap laid on the head of the critical slide it starts: one ExTAP head.
e.cut(94.5, 0); e.long(94.5, 0).ex = True
# 97.5 and 101: consecutive groups of narrow critical traces travel
# right to left. Swipe both groups on the floor, with no AIR line.
e.c.lines = [x for x in e.c.lines if x.points[0][0] not in (e.t(97.5), e.t(101))]
e.kind(97.5, 12, 'FLK'); e.note(97.5, 12).flick = 'L'
for i, cell in enumerate((8, 5, 3), 1): e.add('FLK', 97.5 + i / 16, cell, 4, flick='L')
e.kind(97.75, 1, 'FLK'); e.note(97.75, 1).flick = 'L'
for m in (101, 101.25): e.swipe(m, 14, 'L')
# 145, 145.25: each slide has a headless twin on it in PJSK that ends a lane further in: the same note twice.
e.drop(148, 3, end=True); e.drop(148, 12, end=True)
# 78-79: all four fans are right flicks in PJSK. Keep the drawn
# trails and play the four short sweeps in their original direction.
for m in (78.375, 78.75, 79.125, 79.5): e.swipe(m, 1, 'R')
save(e, 691, 37)
