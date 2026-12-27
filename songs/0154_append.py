"""地球最後の告白を APPEND"""
from song import *
e = start()
# 49.375, 50.375: the free hand strikes across a held note. Keep the
# five-key span. Its overlap with the held note is present in PJSK.
# 53.5, 54.5, 55.5: thirteen traces 1/48 apart to and fro over half the field -> one scrub, left and right, 1/16 a stroke
for m, cell in ((53.5, 0), (54.5, 8), (55.5, 0)):
    e.clear(m, m+.26, ('FLK',), (cell, cell+8))
    for i in range(5): e.add('FLK', m+i/16, cell+(0 if i%2 else 2), 6, flick='L' if i%2 else 'R')
# 61.125, 61.25: the right hand goes up with the first, the left with the second
e.air(61.125, 14, 'AUR')
# 90.5-90.875: full width four times, 0.16 s apart, and the slides right after: up only with the last
for n in e.c.notes:
    if e.t(90.5) <= n.tick < e.t(90.875): n.air = ''

# 37-40: sustain the hold releases over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((37.25, 0, 4), (37.75, 4, 0), (38.25, 8, 12), (38.75, 12, 12), (39.25, 12, 8),
                (39.75, 8, 12), (40.25, 4, 0), (40.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 45-48: sustain the hold releases over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((45.25, 12, 8), (45.75, 8, 12), (46.25, 4, 0), (46.75, 0, 0), (47.25, 0, 4),
                (47.75, 4, 0), (48.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 76: open out from the paired flicks to the next chord.
e.line(76, 0, 76.375, 0)
e.line(76, 8, 76.375, 12)
save(e, 154, 33)
