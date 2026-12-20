"""M@GICAL☆CURE! LOVE ♥ SHOT! MASTER"""
from song import *
e = start()
# 28-31: keep both gold taps across each widening strip.
# Hit the exposed half with the free hand, without narrowing
# the strip. Preserve the two long flickering edges at 64.
# 39, 47 and 83: stay up across the rest between pairs,
# returning to the same side for the next chord.
for m, k in ((39.125, 10), (47.125, 5), (83.125, 1)):
    e.line(m, k, m + .375, k)
# 41, 49 and 85: the two centre flicks belong to different
# hands. Restore the first while keeping the outer taps.
for m, side in ((41.625, 'AUL'), (49.625, 'AUR'), (85.625, 'AUL')):
    e.air(m, 6, side)
save(e, 552, 30)
