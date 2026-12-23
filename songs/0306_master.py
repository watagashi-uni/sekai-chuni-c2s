"""1925 MASTER"""
from song import *
e = start()
# 45 and 49: a gold key at one edge is flicked up, the other hand taps
# the two triplets beside it, and a wide key closes the beat. The
# flicked hand stays up and comes down on that wide key. 46 and 50
# have a flick on every beat, by turns, and keep them short.
for m, x, y in ((45, 12, 12), (45.5, 0, 0), (49, 0, 0), (49.5, 11, 11)):
    e.line(m, x, m+.25, y)
# 58 and 66: the last pair of a build-up is flicked up by both hands,
# with nothing until the next part.
e.line(58.5, 0, 58.75, 5)
e.line(58.5, 12, 58+5/6, 8)
e.line(66.5, 0, 67, 0)
e.line(66.5, 8, 67, 11)
save(e, 306, 28)
