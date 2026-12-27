"""花を唄う MASTER"""
from song import *

e = start()
# m10.7083: the second diagonal starts beside the end of
# the first. Preserve that attack and the following taps.
# m25: seven distinct holds fan across the floor. m50-51:
# keep both the short holds and the little shaking releases.

# 2 and 4: alternate the hold releases, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((2.625, 0, 4), (4.625, 12, 8)):
    e.line(m, x, m+5/24, y)
# 4 and 49: carry the left hold releases across the gaps to the next
# taps.
for m, x, y in ((4.875, 0, 4), (49.875, 0, 5)):
    e.line(m, x, m+0.125, y)
# 27: carry both flicks to the right in parallel across the rest.
e.line(27.5, 0, 27.625, 5)
e.line(27.5, 8, 27.625, 12)
# 30 and 38: keep both hands up from the lifts to the next pair of
# hits.
for m in (30, 38):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 12, m+0.25, 7)
save(e, 137, 30)
