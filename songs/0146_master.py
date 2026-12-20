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
save(e, 146, 29)
