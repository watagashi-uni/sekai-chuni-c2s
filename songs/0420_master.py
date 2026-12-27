"""imaginary love story MASTER"""
from song import *
e = start()
# m18.5, 40.375 and 58. Keep the narrow shaking strips
# through the taps and the shorter handovers. The mirrored
# pair at 58.75 still releases at two distinct times.
# m85.125 and 85.625. The centre hits touch the moving
# edge of each bend. Keep the clear part gold.
# m88-91. Both halves taper to the centre without an up.

# 5: keep the left hand up from the hold release to the next tap while
# the right takes the intervening tap.
e.line(5, 0, 5.25, 5)
# 9, 13 and 48: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((9, 0, 0), (9, 8, 12), (13, 0, 0), (13, 8, 12), (48.5, 0, 0), (48.5, 8, 11)):
    e.line(m, x, m+0.25, y)
# 22 and 61: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((22.25, 8, 11), (61.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 31, 71 and 87: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((31.875, 0, 0), (71.375, 8, 13), (87.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 42: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(42.375, 8, 42.75, 13)
save(e, 420, 31)
