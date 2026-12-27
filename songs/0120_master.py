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

# 34-39: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((34, 4, 0), (35.5, 4, 0), (38, 8, 13), (39.5, 8, 13)):
    e.line(m, x, m+0.25, y)
# 52-57: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((52, 12, 12), (53, 0, 0), (56, 0, 4), (57, 12, 8)):
    e.line(m, x, m+0.25, y)
# 70-75: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((70, 0, 5), (71, 12, 8), (72, 4, 0), (72.5, 8, 12), (73, 0, 4), (73.5, 8, 12),
                (74, 12, 8), (75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 76-80: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((76, 8, 12), (76.5, 4, 0), (77, 12, 8), (77.5, 4, 0), (78, 0, 5), (79, 12, 8),
                (80, 4, 0), (80.5, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 120, 29)
