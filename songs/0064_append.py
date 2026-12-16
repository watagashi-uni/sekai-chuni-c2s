"""ステラ APPEND"""
from song import *
e = start()
# 57: a slide that starts on a trace: an ExTAP.
e.long(57, 2).ex = True
# 72.5, 73.5: traces along the second slide as it crosses the first. They were on the first one, which stays where it is.
for m, key, way in ((72.5, 5, (4, 7, 9, 12)), (73.5, 9, (8, 5, 3, 0))):
    first = e.long(m - .25, 1 if m < 73 else 13); second = e.long(m, key)
    first.points = [q for q in first.points if not e.t(m) < q[0] < e.t(m + .06)]
    second.points = [(e.t(m) + 8 * i, cell, 4, True) for i, cell in enumerate(way)] + [second.points[-1]]
save(e, 64, 31)
