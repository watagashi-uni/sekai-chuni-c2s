"""いちにのさんで MASTER"""
from song import *
e = start()

# m16.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(16.625, 0, 'CHR')
e.line(16.625, 0, 16.75, 5)
e.line(20, 0, 20.125)
e.line(22, 0, 22.125)
e.kind(22, 12, 'CHR')
e.line(22, 12, 22.125, 7)

# 15 and 40: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((15.75, 12), (40.75, 0)):
    e.line(m, x, m+0.125, x)
# 18 and 43: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((18.75, 0), (43.75, 12)):
    e.line(m, x, m+0.25, x)
# 19 and 44: alternate the flicks over the rests, starting on the
# right.
for m, x in ((19.25, 12), (44.25, 0)):
    e.line(m, x, m+5/24, x)
# 19 and 44: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((19.75, 8, 12), (44.75, 0, 0)):
    e.line(m, x, m+0.125, y)
save(e, 292, 26)
