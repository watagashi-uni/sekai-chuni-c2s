"""セカイはまだ始まってすらいない MASTER"""
from song import *
e = start()
# 12 and 32: keep the two outer right lifts and the three
# widening ups, 217 ms apart. The wide hits can alternate.
e.air(12.625, 8, 'AUR')
e.air(32.625, 6)
e.air(32.75, 5)

# 41-44 and 52: the tip belongs to the hand that will hit the
# following outside key. The other hand covers the centre.
for m, x, way in ((41.5, 12, 'AUR'), (41.75, 1, 'AUL'), (42.5, 7, 'AIR'),
                  (44.125, 1, 'AUL'), (52.125, 12, 'AUR')):
    e.long(m, x).air = way
e.air(44, 13, 'AUR')
e.air(52, 1, 'AUL')

# 54: the centre up hangs over a full empty bar until the
# original gold centre key. The left hand begins the next hold.
e.kind(54, 7, 'CHR')
e.line(54, 7, 55, 8)

# 9: carry the left slide release straight up to the next tap.
e.line(9, 0, 9.1875, 0)
save(e, 51, 29)
