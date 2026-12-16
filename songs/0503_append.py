"""超最終鬼畜妹フランドール・Ｓ APPEND"""
from song import *
e = start(2)
# 32: one guide alone across the bar: the arm goes over, nothing else
e.kind(33, 6, 'CHR'); e.note(33, 6).flick = ''
e.line(32, 1, 33, 6, via=[(32.25, 9, 3, 5.0), (32.5, 12, 3, 5.0), (32.75, 10, 3, 5.0)])
e.c.crushes = [z for z in e.c.crushes if not e.t(32)<=z.tick<e.t(33.6)]
# 33.25: the same flick up five times -> one AIR and the plates above it
e.clear(33.25, 33.51, ('FLK',))
e.add('CHR', 33.25, 8, 8, 'AIR'); e.crush(33.3125, 33.5, 8, 8, height=3, height2=6, every=1/16)
# 34-40: both hands held under a run in the middle: the holds go, the run is left and right
for m, k in ((34, 1), (34, 13), (38, 1), (38, 13)): e.unhold(m, k, 'CHR')
rows = {}
for n in e.c.notes:
    if e.t(34.1)<=n.tick<e.t(39.99) and n.kind == 'TAP': rows.setdefault(n.tick, []).append(n)
ticks = sorted(rows); hand = 0
for i, t in enumerate(ticks):
    wide = len(rows[t]) == 1 and rows[t][0].width>=8
    if not wide: hand = 0; continue
    n = rows[t][0]; n.cell, n.width = ((2, 6), (8, 6))[hand]; hand^=1
# 64: a big hit; the bar after it is empty in PJSK and stays so
e.long(64, 12, end=True).air = 'AUR'; e.note(64, 1).air = 'AUL'; e.note(64, 1).width = 8
e.burst(64)
# 82.5: rows of flicks up after two slides -> up once, plates over both sides
e.clear(82.53, 82.76, ('FLK',))
for cell, cell2 in ((0, 2), (8, 10)): e.crush(82.5625, 82.75, cell, 8, height=2.5, cell2=cell2, w2=4, height2=6.5, every=1/16)
# the end: both arms up from the last slides, down through the plates
e.clear(105, 107.5, ('FLK', 'CHR', 'TAP'))
for k in (1, 14): e.line(104.25, k, 105.25)
e.slam(105.25)
save(e, 503, 35)
