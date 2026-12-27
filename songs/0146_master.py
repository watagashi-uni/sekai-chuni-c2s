"""リモコン MASTER"""
from song import *
e = start()
# 39 and 43: right edge then left toward the middle, one
# swipe per hand. 69: alternate right, left and right as the
# key grows. Keep the long closing weave without new starts.
for m in (39.75, 43.75):
    e.air(m, 11, 'AUR')
e.air(69.5, 7, 'AUR')
e.air(69.625, 5, 'AUL')

# 17: carry the right flick straight up to the next slide.
e.line(17.125, 11, 17.375, 8)
# 17 and 19: hold both slide releases up to the next chord.
for m, x, y in ((17.75, 0, 5), (17.75, 8, 12), (19.375, 0, 5), (19.375, 12, 12)):
    e.line(m, x, m+0.25, y)
# 38 and 46: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((38.25, 11), (46.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 146, 29)
