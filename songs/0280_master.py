"""虚ろを扇ぐ MASTER"""
from song import *
e = start()

# m43.625: Keep the source lifts on the original hits and releases.
e.air(43.625, 4, 'AIR')

# m24.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(24.25, 0, 24.5, 0)
e.line(24.25, 8, 24.5, 12)
e.line(31.75, 0, 32, 5)
e.line(31.75, 12, 32, 12)
e.line(45.75, 0, 46, 0)
e.line(45.75, 5, 46, 7)
e.line(47.75, 7, 48)
e.line(47.75, 12, 48, 7)

# 21: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(21, 0, 21.25, 0)
# 40, 41 and 42: carry the right-hand hold releases to the next taps
# while the left hand takes the long notes.
for m in (40.5, 41, 41.5, 42, 42.5):
    e.line(m, 12, m+0.1875, 12)
# 55 and 57: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((55.5, 8, 12), (55.75, 0, 4), (57.125, 8, 12)):
    e.line(m, x, m+0.25, y)
# 59: open out from the paired flicks to the next chord.
e.line(59.75, 0, 60, 0)
e.line(59.75, 8, 60, 12)
# 69-74: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((69.75, 12), (71.75, 0), (73.75, 12), (74.75, 0)):
    e.line(m, x, m+0.25, x)
# 74: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(74.25, 0, 74.5, 0)
save(e, 280, 27)
