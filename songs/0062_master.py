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

# 14 and 22: alternate the flicks over the rests, starting on the left.
for m, x, y in ((14+5/12, 4, 0), (22+5/12, 8, 12)):
    e.line(m, x, m+0.25, y)
# 14 and 22: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((14+2/3, 12, 8), (22+2/3, 0, 4)):
    e.line(m, x, m+0.5, y)
# 15 and 23: alternate the slide releases, starting on the left. Leave
# the ground notes to the opposite hand.
for m, x in ((15.75, 0), (23.75, 12)):
    e.line(m, x, m+0.25, x)
save(e, 62, 29)
