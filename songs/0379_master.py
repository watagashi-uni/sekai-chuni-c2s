"""ずんだパーリナイ MASTER"""
from song import *
e = start()
# m25 and 29. The middle tap keeps the other hand busy.
# Lift on the second of each outer pair, 200 ms apart.

# m42, 46, 98 and 102. Each short gold curve starts exactly
# against the pulsing edge. Rounding puts half a key of its
# head inside the wide slide. Keep the three clear keys for
# that attack and leave all following control points intact.
for m, x in ((42.5, 3), (46.5, 10), (98.5, 10), (102.5, 3)):
    l = e.long(m, x)
    l.points[0] = (l.tick, x, 3, True)
    l.ex = True

# m49-53. Keep the rabbit, the Zs and both
# waving lines through the half-speed section.

# m105.5. Alternate right and left on the two full swipes
# and the closer pair that follows. At 170 BPM even the two
# left lifts are still 265 ms apart.
e.air(105.5, 12, 'AUR')
e.air(105.625, 3, 'AUL')

# m37.4375 and 39.4375: each centre up answers the moving
# edge. Hold it in the air to the last beat, leaving a beat
# to return before the two hands play together again.
for m in (37, 39):
    e.kind(m + 7/16, 8, 'CHR')
    e.line(m + 7/16, 8, m + .75)
save(e, 379, 31)
