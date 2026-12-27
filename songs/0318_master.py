"""Sharing The World MASTER"""
from song import *
e = start()

# m8.75: carry the lifts across the gap to the next keys.
e.line(8.75, 0, 9, 0)
e.line(8.75, 11, 9, 7)
e.line(29, 3, 29.25, 3)
e.line(29, 9, 29.25, 13)
e.line(46.625, 5, 46.875, 0)
e.line(46.625, 13, 46.875, 8)
e.line(48.625, 0, 48.875, 5)
e.line(48.625, 13, 48.875, 13)

# 5: alternate the flicks, starting on the right. Leave the offbeats to
# the opposite hand.
for m, x in ((5, 12), (5.25, 0)):
    e.line(m, x, m+0.25, x)
# 5: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(5.5, 12, 5.75, 12)
# 5 and 6: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((5.75, 0), (6, 12)):
    e.line(m, x, m+0.25, x)
# 6: keep the left hand up from the slide release to the next tap while
# the right takes the intervening tap.
e.line(6.5, 0, 6.75, 0)
# 32 and 40: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((32.5, 0, 0), (40.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 73, 74 and 75: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((73.625, 8, 12), (74, 0, 4), (74.625, 8, 12), (75, 0, 4)):
    e.line(m, x, m+0.125, y)
save(e, 318, 27)
