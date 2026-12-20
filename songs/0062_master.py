"""ジャックポットサッドガール MASTER"""
from song import *
e = start()
# 49-50: one hand lifts over the other hand's long diagonal
# each time. Follow the landing right, then straight down.
for m, x, y in ((49.5, 8, 13), (50.5, 1, 1)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+5/12, y)

# 65: left takes the broad up; right takes the outside one.
e.air(65.75, 6)
save(e, 62, 29)
