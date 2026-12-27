"""青く駆けろ！ MASTER"""
from song import *
e = start()

# m44: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(44, 0, 44.25, 4)
e.kind(45, 0, 'CHR')
e.line(45, 0, 45.25, 4)
e.kind(46, 0, 'CHR')
e.line(46, 0, 46.25)
e.kind(47, 0, 'CHR')
e.line(47, 0, 47.25)

# 8, 26 and 54: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((8, 11, 12), (26, 0, 0), (54.875, 4, 0)):
    e.line(m, x, m+0.25, y)
# 44-47: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((44.375, 12, 8), (45.375, 0, 4), (46.375, 12, 8), (47.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 44, 45 and 46: the paired lifts lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(44.75, 4, 12, 45, 0)
e.land_pair(45.75, 0, 8, 46, 0)
e.land_pair(46.75, 0, 8, 47, 0)
# 47 and 67: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((47.75, 4, 0), (47.75, 12, 12), (67.75, 0, 0), (67.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 60, 61 and 62: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((60.125, 12), (61.125, 0), (62.125, 12)):
    e.line(m, x, m+0.25, x)
save(e, 93, 27)
