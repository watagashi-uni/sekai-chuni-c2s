"""心予報 MASTER"""
from song import *
e = start()
# 45.875, 52.875 and 64.875: two wide flicks 0.21 s apart, the first
# of which lost its lift in the draft. 56.875 has kept both.
e.air(45.875, 12)
e.air(52.875, 8, 'AUR')
e.air(64.875, 8, 'AUR')

# 1.75-4: the opening phrases end with one hand up, then the other,
# before the next chord. Each stays up from its flick, and they come
# down on that chord together.
for m, x, end, y in ((1.75, 1, 2.25, 1), (2, 9, 2.25, 9), (3.75, 12, 4.25, 9), (4, 1, 4.25, 1),
                     (25.25, 1, 25.625, 0), (25.25, 9, 25.625, 9)):
    e.line(m, x, end, y)

# 21 and 22: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((21, 8, 8), (22.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 22 and 23: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((22.5, 12, 8), (22.75, 0, 4), (23, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 32 and 36: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32, 8, 12), (36, 0, 0)):
    e.line(m, x, m+0.25, y)
# 45 and 66: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((45.25, 0, 0), (66.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 53, 54 and 61: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((53.9375, 0), (54.9375, 11), (61.9375, 0)):
    e.line(m, x, m+0.3125, x)
# 60: carry the paired slide releases over the gap to the two new
# heads.
e.line(60.375, 0, 60.625, 0)
e.line(60.375, 8, 60.625, 8)
save(e, 188, 28)
