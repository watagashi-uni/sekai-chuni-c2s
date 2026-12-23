"""Forward MASTER"""
from song import *
e = start()

# 7.75, 27.25, 49.875: side flicks 0.21 s apart, the other hand on the
# next one or on half of it. 39.375 and 47.375 the same into the wide
# accent. The draft kept only the last of each run.
for m, x, way in ((7.75, 10, 'AUR'), (27.25, 13, 'AIR'), (39.375, 7, 'AUR'), (47.375, 7, 'AUL'), (49.875, 10, 'AUR')):
    e.air(m, x, way)
# 37 and 38: the wide accents lift as at 39, 45, 46 and 47.
for m in (37, 38):
    e.air(m, 8)

# 35: one of the two hands flicks on every beat, by turns, and lands on
# its next note. The other one only taps meanwhile.
for m, x, y in ((35, 9, 10), (35.25, 4, 5), (35.5, 12, 13)):
    e.line(m, x, m+.25, y)
save(e, 55, 28)
