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
save(e, 21, 31)
