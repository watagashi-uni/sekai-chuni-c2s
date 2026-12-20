"""Color of Drops MASTER"""
from song import *
e = start()
# 1-8: one hand sustains the outer hold while the other lifts
# into its next tap. Keep the left-hand pickup at 8 on its side.
for m, x, y in ((1.875, 13, 8), (2.875, 1, 1), (5.875, 1, 6), (8.125, 1, 1)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.375, y)

# 16 and 58: the same full-panel accent hangs until the new chord.
for m in (16, 58):
    e.line(m, 7, m+.375, 8)

# 50: both outward lifts repeat after 197 ms on wider panels.
e.air(50.125, 1, 'AUL')
e.air(50.125, 12, 'AUR')
save(e, 89, 29)
