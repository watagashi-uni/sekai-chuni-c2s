"""Brand New Day APPEND"""
from song import *
e = start()
# 0: two straight guides from separate hits, no flick. Keep each sweep on the
# floor at one width; snapping the traces in between puts dents in both edges.
e.c.lines = []
e.c.longs = [l for l in e.c.longs if l.tick != 0]
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(.25) and n.cell >= 7)]
for m, x in ((0, 11), (.25, 8)):
    e.slide(*((m + i/24, x - 8*i/6, 5, i in (0, 6)) for i in range(7)))
# 39.25 (the arrow at its end), 40, 80 (shaking over half the field), 98.6 (the four slides jump aside):
# effects, kept as PJSK draws them.
# 52, 92: four chords of flicks 0.22 s apart, both hands in each: up with the last
for n in e.c.notes:
    if e.t(52) <= n.tick < e.t(52.4) or e.t(92) <= n.tick < e.t(92.4): n.air = ''
# 65.75-67: one hand follows the traces while the other taps. Keep the
# sixteenths visible, a key apart on the way out and two on the return
# sweep. Turn sharply on 66.25, without changing width at the turn.
for m, key in ((65.75, 6), (66, 6), (66.75, 8)): e.cut(m, key)
e.clear(65.75, 67 + 1/384, ('FLK',))
e.slide(*((65.75 + i/16, 4 - i, 4) for i in range(5)), air='AIR')
e.slide(*((66 + i/16, 13 - 2*abs(4 - i), 3) for i in range(9)), ex=True)
e.slide(*((66.75 + i/16, 8 + i, 4) for i in range(5)))
save(e, 128, 35)
