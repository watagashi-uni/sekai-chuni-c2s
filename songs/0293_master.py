"""アイロニ MASTER"""
from song import *
e = start()
# 8: two short shaking strips in the middle are flicked up and the
# song stops for more than a bar. Both hands stay up until 9.
e.line(8.1875, 5, 9, 0)
e.line(8.1875, 8, 9, 7)
# 43 and 46: a full-width pair of strips ends in a flick of both hands
# and the next phrase starts after a rest, one hand after the other.
for m, l, x, r, y in ((43+7/12, 43.875, 5, 43.75, 11), (46+17/24, 46+5/6, 3, 46.875, 8)):
    e.line(m, 0, l, x)
    e.line(m, 8, r, y)
save(e, 293, 28)
