"""アイノマテリアル MASTER"""
from song import *
e = start()

# m9.375: carry the lifts across the gap to the next keys.
e.kind(9.375, 4, 'CHR')
e.line(9.375, 4, 9.625, 0)
e.kind(9.375, 8, 'CHR')
e.line(9.375, 8, 9.625, 7)
e.kind(13.375, 0, 'CHR')
e.line(13.375, 0, 13.625, 5)
e.kind(13.375, 12, 'CHR')
e.line(13.375, 12, 13.625, 12)
e.kind(35.375, 4, 'CHR')
e.line(35.375, 4, 35.625, 5)
e.kind(35.375, 12, 'CHR')
e.line(35.375, 12, 35.625, 12)
e.kind(43.375, 0, 'CHR')
e.line(43.375, 0, 43.625, 0)
e.kind(43.375, 4, 'CHR')
e.line(43.375, 4, 43.625, 7)

# 17, 19 and 21: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((17, 0), (19, 11), (21, 0)):
    e.line(m, x, m+0.25, x)
# 25 and 27: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((25, 13, 11), (27, 0, 3)):
    e.line(m, x, m+0.25, y)
# 38: open out from the paired slide releases to the next chord.
e.line(38.625, 5, 38.875, 0)
e.line(38.625, 8, 38.875, 8)
# 52 and 54: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((52.5, 12), (54.5, 0)):
    e.line(m, x, m+0.125, x)
# 56: alternate the flicks, starting on the right. Leave the ground
# notes to the opposite hand.
for m, x in ((56, 11), (56.5, 0)):
    e.line(m, x, m+0.125, x)
save(e, 144, 27)
