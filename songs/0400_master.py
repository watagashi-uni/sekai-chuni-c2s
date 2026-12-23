"""我らステインバスターズ！ MASTER"""
from song import *
e = start()

# 0, 41 and 45: both slides open outwards and end on a flick. The
# half beat after is empty, both hands stay up until the next pair.
e.line(0.75, 2, 1, 2); e.line(0.75, 13, 1, 13)
e.line(41.25, 2, 41.5, 2); e.line(41.25, 13, 41.5, 14)
e.line(45.25, 2, 45.5, 1); e.line(45.25, 13, 45.5, 13)

# 15, 36 and 39: one hand has the drawn strip (a flag, stairs, a
# bucket) for half a bar. The other was flicked up off its gold key,
# its next one is the head half a bar on.
e.line(15, 1, 15.5, 1)
e.line(36, 6, 36.5, 9)
e.line(39, 14, 39.5, 14)
save(e, 400, 28)
