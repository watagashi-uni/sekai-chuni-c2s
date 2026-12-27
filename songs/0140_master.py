"""アイスドロップ MASTER"""
from song import *
e = start()

# m7.5: carry the lifts across the gap to the next keys.
e.line(7.5, 0, 8, 0)
e.line(7.5, 12, 8, 7)
e.kind(21.375, 0, 'CHR')
e.line(21.375, 0, 21.625, 4)
e.kind(21.375, 12, 'CHR')
e.line(21.375, 12, 21.625, 12)
e.kind(37.375, 0, 'CHR')
e.line(37.375, 0, 37.625, 0)
e.kind(37.375, 12, 'CHR')
e.line(37.375, 12, 37.625, 8)
e.line(55.375, 0, 55.625, 5)
e.line(55.375, 7, 55.625, 12)

# m3.6875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(3.6875, 7, 'CHR')
e.kind(62.25, 5, 'CHR')

# 9 and 13: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9.75, 4, 0), (13.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 19 and 35: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((19, 12, 8), (35, 0, 4)):
    e.line(m, x, m+0.25, y)
# 48 and 56: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((48, 12), (56, 0)):
    e.line(m, x, m+0.25, x)
save(e, 140, 27)
