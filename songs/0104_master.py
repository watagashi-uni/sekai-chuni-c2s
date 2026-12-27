"""サンドリヨン 10th Anniversary MASTER"""
from song import *
e = start()

# 39 and 40: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((39.375, 12), (40.375, 0)):
    e.line(m, x, m+0.25, x)
# 41: keep the right hand up from the flick to the next hold while the
# left follows the long note.
e.line(41, 11, 41.25, 13)
# 42: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((42, 0, 0), (42.25, 9, 11)):
    e.line(m, x, m+0.25, y)
# 65: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((65.5, 0, 3), (65.75, 8, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 104, 29)
