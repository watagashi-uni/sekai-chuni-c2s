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
# 97.5-97.75 and 101-101.25: critical traces down a guide in steps, 1/16 and 1/24 apart, a sweep along
# the ground from right to left; the same sweep comes right after each (97.25, 101.25) and is FLKs.
# These were an AIR line off a trace (no flick to lift from) with the traces under it gone: FLKs as well.
e.c.lines = [x for x in e.c.lines if x.points[0][0] not in (e.t(97.5), e.t(101))]
e.kind(97.5, 12, 'FLK'); e.note(97.5, 12).flick = 'R'
for i, cell in enumerate((8, 5, 3), 1): e.add('FLK', 97.5 + i / 16, cell, 4)
e.kind(97.75, 1, 'FLK'); e.note(97.75, 1).flick = 'L'
# 101 is 1/24 a step: dense, a SLIDE (as the draft makes the one at 101.25).
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(101) and n.cell >= 11 or n.tick == e.t(101.25) and n.cell == 4)]
e.slide((101, 12, 3), *((101 + i / 24, cell, 3, False) for i, cell in enumerate((11, 9, 8, 7, 5), 1)), (101.25, 4, 3))
# 145, 145.25: each slide has a headless twin on it in PJSK that ends a lane further in: the same note twice.
e.drop(148, 3, end=True); e.drop(148, 12, end=True)
save(e, 691, 37)
