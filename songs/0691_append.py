"""0.0000034 APPEND"""
from song import *
e = start()
# 0-3.375: three slides that shake a lane to and fro every 1/96, under guides that show their shape:
# an effect. The middle one widens from the centre to the whole field (as its guide does), the two
# critical ones that start inside it at 1.25 and 2 stay where they are and lift at the end.
e.drop(0, 8); e.slide((0, 7, 3), (3.375, 0, 16))
e.drop(1.25, 5); e.hold(1.25, 3.375, 4, 3, air='AIR')
e.drop(2, 10); e.hold(2, 3.375, 9, 3, air='AIR')
# 39: the slide that ends at 39 goes on, headless in PJSK, from the same place a tick later, shaking
# to the flick up at 39.75. One slide, the join a visible node, the shaking part straight: a head
# struck a tick after letting go of the same keys is not playable.
e.drop(39.0026, 8)
l = e.long(38.25, 8); l.points.append((e.t(39.75), 7, 3, True)); l.air = 'AIR'
# 70: the hold at 70 (PJSK 2.7-5.3) was rounded to 3-6 and lies under the head at 70.5 (5.3-8): 3-5.
l = e.long(70, 4); l.points = [(t, 3, 2, *shown) for t, _, _, *shown in l.points]
# 72: two heads side by side in PJSK (6.7-9.3, 9.3-12) share a key once rounded: the hold gives it up.
l = e.long(72, 10); l.points = [(t, 10, 2, *shown) for t, _, _, *shown in l.points]
# 94.5: a critical tap laid on the head of the critical slide it starts: one ExTAP head.
e.cut(94.5, 0); e.long(94.5, 0).ex = True
# 97.5-97.75 and 101-101.25: critical traces down a guide in steps, 1/16 and 1/24 apart, a sweep along
# the ground from right to left; the same sweep comes right after each (97.25, 101.25) and is FLKs.
# These were an AIR line off a trace (no flick to lift from) with the traces under it gone: FLKs as well.
e.c.lines = [x for x in e.c.lines if x.points[0][0] not in (e.t(97.5), e.t(101))]
e.kind(97.5, 12, 'FLK'); e.note(97.5, 12).flick = 'R'
for i, cell in enumerate((8, 5, 3), 1): e.add('FLK', 97.5 + i / 16, cell, 4)
e.kind(97.75, 1, 'FLK'); e.note(97.75, 1).flick = 'L'
e.kind(101, 13, 'FLK'); e.note(101, 13).flick = 'R'
for i, cell in enumerate((11, 9, 8, 7, 5), 1): e.add('FLK', 101 + i / 24, cell, 3)
e.kind(101.25, 5, 'FLK'); e.note(101.25, 5).flick = 'L'
# 102, 102.75, 103.5, 105: slides that shake every 1/64 as they widen to a trace: straight, widening.
# 102.75 widens only after the TAP beside it at 103 (0-5), so as not to lie over it.
for m, m2, a, b in ((102, 102.375, (9, 3), (8, 5)), (102.75, 103.125, (5, 4), (4, 7)), (103.5, 103.875, (13, 3), (11, 5)), (105, 105.5, (13, 3), (11, 5))):
    e.drop(m, a[0] + 1); e.slide((m, *a), *([(103, 5, 4, False)] if m == 102.75 else []), (m2, *b))
# 145, 145.25: each slide has a headless twin on it in PJSK that ends a lane further in: the same note twice.
e.drop(148, 3, end=True); e.drop(148, 12, end=True)
save(e, 691, 37)
