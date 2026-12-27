"""脱法ロック MASTER"""
from song import *
e = start()
# m6-7 and 29.375. Keep the repeated exchanges, including the
# changes of width and all the steps in the second pair.
# m41-42. Right stays on the curves and left has two flicks
# 194 ms apart each time, so lift on the second only.

# m52. No other hits accompany the two right-half ups.
# Left can start at the inside edge, right takes the repeat.
e.air(52, 10)

# m70.625. Both halves hit twice, leaving no spare hand for
# the first lift. Keep both pairs and lift together at 70.75.

# 19: carry the paired slide releases over the gap to the two new
# heads.
e.line(19.6875, 4, 19.875, 4)
e.line(19.6875, 8, 19.875, 8)
# 24: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(24.25, 0, 24.625)
e.line(24.25, 8, 24.625, 8)
# 48: sustain the central flick over the rest and land on the tap.
e.line(48.75, 5, 49, 0)
# 62: carry the right flick straight up to the next slide.
e.line(62.625, 9, 62.875, 12)
save(e, 21, 31)
