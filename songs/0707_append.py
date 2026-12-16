"""さいたま2000 APPEND"""
from song import *
e = start()
# 34: a wide hit drawn broken, its other half a trace 0.009 s late. A plain trace is on keys that are down
# already: nothing to strike, as at 35-41. (Here it follows a SLIDE and the draft made a FLK of it.)
e.cut(34.0078, 3)
# 42-49: there the late half is flicked outwards: one hand strikes, the other swipes. On each other they
# cannot be read, so each has its side.
for m, cell, w, at, end in ((42, 4, 12, 8, 0), (43, 4, 12, 7, 0), (44, 4, 9, 6, 0), (45, 4, 7, 6, 0), (46, 0, 12, 8, 16), (47, 0, 12, 9, 16), (48, 3, 9, 10, 16), (49, 5, 7, 10, 16)):
    flick = e.note(m, 1 if end == 0 else 15, ('FLK',), slack=4); flick.tick = e.t(m)
    hit = next(n for n in e.c.notes if n.tick == e.t(m) and (n.cell, n.width) == (cell, w))
    if end == 0: flick.cell, flick.width = 0, at; hit.cell, hit.width = at, cell + w - at
    else: flick.cell, flick.width = at, 16 - at; hit.width = at - cell
# 50.5-52.5: the wide note as wide as the two held notes it joins.
for m in (50.5, 51.5, 52.5): e.place(m, 8, 1, 14)
save(e, 707, 33)
