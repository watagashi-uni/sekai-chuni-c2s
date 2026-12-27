"""アスノヨゾラ哨戒班 MASTER"""
from song import *
e = start()

# 43 and 44: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((43.875, 12), (44.875, 0)):
    e.line(m, x, m+0.25, x)
# 46 and 49: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((46.875, 3, 0), (49.875, 9, 12)):
    e.line(m, x, m+0.25, y)
# 63: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(63.875, 0, 64.25, 0)
# 81 and 82: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((81.875, 8, 12), (82.875, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 18, 29)
