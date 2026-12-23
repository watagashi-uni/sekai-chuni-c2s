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
save(e, 188, 28)
