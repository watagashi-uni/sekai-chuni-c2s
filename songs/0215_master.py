"""ジウダス MASTER"""
from song import *
e = start()
# 20 and 26: the flicked hand has nothing to play until the
# hold it opens. It stays up for that rest.
for m in (20, 26):
    e.line(m, 12, m+5/12, 12)
# 57, 59, 65 and 67: the tip of the short strip is flicked at
# the end of each braid. Up, and down on the next beat.
for m, x, y in ((57, 9, 12), (59, 5, 0), (65, 0, 4), (67, 13, 8)):
    e.line(m, x, m+.25, y)
# 79: both strips end in a lift before the closing pair.
for x, y in ((5, 0), (12, 8)):
    e.line(79+1/6, x, 79.5, y)

# 18: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(18, 0, 18.5, 0)
save(e, 215, 28)
