"""アイドル新鋭隊 MASTER"""
from song import *
e = start()
# 5, 9, 57 and 61: the arc takes one hand for the full run.
# The other plays three consecutive flicks 170 ms apart,
# including the inward left-hand steps in 57.
for m, x, y, way in ((5, 9, 11, 'AUR'), (9, 3, 1, 'AUL'),
                     (57, 0, 3, 'AUL'), (61, 9, 11, 'AUR')):
    e.air(m+.5, x, way)
    e.air(m+.625, y, way)
save(e, 57, 29)
