"""タイムマシン MASTER"""
from song import *
e = start()

# m4.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(4.375, 4, 4.75, 7)
e.line(4.375, 12, 4.75)
e.line(32, 1, 32.25, 5)
e.line(32, 9, 32.25)
e.kind(42.625, 0, 'CHR')
e.line(42.625, 0, 43, 0)
e.kind(42.625, 13, 'CHR')
e.line(42.625, 13, 43, 8)

# 1, 2 and 3: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((1, 12, 8), (2, 0, 4), (3, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 23-31: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((23, 0, 4), (23.5, 12, 8), (25, 12, 8), (26, 0, 4), (28, 0, 4), (29, 12, 8),
                (31, 12, 12), (31.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 33, 35 and 37: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((33, 12, 8), (35, 0, 4), (37, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 41: hold both slide releases up to the next chord.
e.line(41.875, 0, 42.125, 0)
e.line(41.875, 9, 42.125, 9)
save(e, 8, 27)
