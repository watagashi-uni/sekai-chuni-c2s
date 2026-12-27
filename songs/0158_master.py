"""ナンセンス文学 MASTER"""
from song import *
e = start()
# 42 and 44: stay up opposite the two long oscillations.
# Land at their actual releases, slightly earlier in the reprise.
e.line(42.25, 12, 42.875, 9)
e.line(44.25, 2, 44.75, 2)

# 26, 34, 62 and 70: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((26, 12), (34, 0), (62, 12), (70, 0)):
    e.line(m, x, m+0.25, x)
# 28 and 36: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((28.25, 0), (36.25, 12)):
    e.line(m, x, m+0.375, x)
# 29: keep the left hand up from the hold release to the next tap while
# the right follows the long note.
e.line(29.75, 0, 30, 0)
# 40 and 67: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((40, 0), (40.25, 8), (67.375, 0)):
    e.line(m, x, m+0.1875, x)
# 41 and 43: alternate the flicks over the rests, starting on the left.
for m, x, y in ((41.875, 0, 3), (43.875, 12, 9)):
    e.line(m, x, m+0.25, y)
# 76: open out from the paired flicks to the next chord.
e.line(76.5, 0, 77, 0)
e.line(76.5, 8, 77, 12)
save(e, 158, 29)
