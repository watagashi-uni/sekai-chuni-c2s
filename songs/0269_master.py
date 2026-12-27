"""ロンリーユニバース MASTER"""
from song import *
e = start()

# m20: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(20, 0, 20.125)
e.line(20, 8, 20.125, 8)
e.line(30.75, 5, 31)
e.line(30.75, 8, 31)

# 22 and 23: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((22.375, 3, 0), (23.375, 9, 12)):
    e.line(m, x, m+0.125, y)
# 25: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(25, 12, 25.125, 12)
# 25: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((25.125, 0), (25.25, 12)):
    e.line(m, x, m+0.125, x)
# 31 and 43: hold both lifts up to the next chord.
for m, x, y in ((31.75, 0, 4), (31.75, 12, 12), (43.875, 5, 0), (43.875, 8, 13)):
    e.line(m, x, m+0.125, y)
# 41 and 42: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((41.6875, 3, 5), (41.6875, 11, None), (42.1875, 5, None), (42.1875, 8, 8)):
    e.line(m, x, m+0.125, y)
# 46: alternate the hold releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((46.375, 12), (46.875, 0)):
    e.line(m, x, m+0.125, x)
save(e, 269, 27)
