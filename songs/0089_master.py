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

# 1 and 5: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((1, 0, 4), (5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 13 and 14: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((13, 8, 8), (13.5, 0, 4), (14, 8, 12), (14.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 33 and 35: hold both flicks up to the next chord.
for m, x, y in ((33.25, 0, 0), (33.25, 11, 7), (35.25, 0, 0), (35.25, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 89, 29)
