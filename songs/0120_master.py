"""いかないで MASTER"""
from song import *
e = start()
# 20, 24 and 68: the lifted hand has one beat while the
# opposite hand takes the offbeat. Land on the unlifted half of
# the next chord. Stop before the two-hand pickups in 25 and 69.
for m, pairs in ((20, ((0, 4), (12, 12), (0, 0), (8, 8), (4, 4), (12, 12))),
                 (24, ((12, 8), (0, 0), (12, 12), (4, 4), (8, 8))),
                 (68, ((0, 4), (12, 12), (0, 0), (8, 8), (4, 4)))):
    for i, (x, y) in enumerate(pairs, 1):
        a = m + i/4
        e.kind(a, x, 'CHR')
        e.line(a, x, a+.25, y)

# 48-50: hold the outside up beside the opposite arc only as
# long as the arc lasts. The last return starts a new right curve.
for a, x, y in ((48.5, 1, 1), (49.5, 13, 13), (50, 1, 1), (50.5, 13, 9)):
    e.kind(a, x, 'CHR')
    if a == 50.5:
        e.long(a+.25, y).ex = True
    e.line(a, x, a+.25, y)
save(e, 120, 29)
