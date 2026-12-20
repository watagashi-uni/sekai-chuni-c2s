"""踊 MASTER"""
from song import *
e = start()
# 1, 3: the outside up lasts as long as the opposite curve.
for m, x, y in ((1.25, 0, 5), (3.25, 12, 7), (3.75, 0, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+(3/8 if m != 3.75 else .25), y)

# 23/24: alternate the left and right outward flicks. 37: right
# edge, then the left hand supplies the wide accent.
e.air(23, 6, 'AUL')
e.air(24, 5, 'AUR')
e.air(37.875, 12)

# 33: trade the two lifts into the next left arc and right hold.
# 55: keep the lifted left hand ready for its matching long arc.
e.kind(33.25, 0, 'CHR')
for m, x, b, y in ((33.25, 0, 33.5, 5), (33.75, 12, 34, 7), (55, 0, 55.625, 0)):
    e.long(b, y).ex = True
    e.line(m, x, b, y)

# 53-54: each successively wider up is a real new attack.
# Alternate hands instead of tying the six strikes together.
for i in range(5):
    e.air(53.625+i/8, 7)
save(e, 205, 29)
