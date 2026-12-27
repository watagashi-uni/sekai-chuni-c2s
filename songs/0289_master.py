"""天ノ弱 MASTER"""
from song import *
e = start()
# 41-43: an answering strike follows the bend by
# 100 ms. Guard the return without shortening the curve.
for m, x in ((41.5, 12), (42.25, 5), (43, 7)):
    e.kind(m, x, 'CHR')
# 10 and 14: the sliding arm rises with the tap and both
# move back one group. At 25 land in order off the sawtooth.
for m in (10.25, 14.25):
    e.kind(m, 4, 'CHR')
    e.line(m, 4, m+.25, 0)
    e.line(m, 12, m+.25, 8)
e.kind(25, 0, 'CHR')
e.line(25, 0, 25.375, 0)
e.line(25, 11, 25.25, 7)

# 41-42: let the raised arm travel over the other hand's arc.
for m, x, y in ((41, 5, 0), (41.75, 12, 7), (42.5, 0, 5)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 50, 58 and 66: on the paired releases, land on the outer
# keys in the order they sound. Keep the broad slide at 58.
for m, x in ((50.5, 0), (58.25, 0), (58.25, 11), (66.5, 12)):
    e.kind(m, x, 'CHR')
e.long(58.5, 0).ex = True
e.line(50.5, 0, 50.75, 0)
e.line(50.5, 5, 50.875, 11)
e.line(58.25, 0, 58.5, 0)
e.line(58.25, 11, 58.5, 8)
e.line(66.5, 7, 66.875, 0)
e.line(66.5, 12, 66.75, 11)

# 11 and 12: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m in (11.75, 12.25, 12.75):
    e.line(m, 8, m+0.25, 12)
# 33 and 37: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((33, 11, 8), (37, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 289, 29)
