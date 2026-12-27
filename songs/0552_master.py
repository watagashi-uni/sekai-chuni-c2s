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

# 8, 12, 20 and 92: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((8, 0, 0), (12, 0, 0), (20, 11, 8), (92, 12, 12)):
    e.line(m, x, m+0.25, y)
# 17: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(17.75, 0, 18, 0)
# 24 and 25: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((24.375, 11), (25.375, 0)):
    e.line(m, x, m+0.375, x)
# 26: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((26, 9), (26.875, 0)):
    e.line(m, x, m+0.25, x)
# 26: alternate the flicks over the rests, starting on the left.
for m, x in ((26.375, 0), (26.625, 8)):
    e.line(m, x, m+0.25, x)
# 88, 89 and 90: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((88.25, 0, 4), (88.75, 4, 4), (89.25, 0, 4), (89.75, 0, 0), (90.25, 0, 5)):
    e.line(m, x, m+0.25, y)
save(e, 552, 30)
