"""ビバハピ MASTER"""
from song import *
e = start()
# 27: the left hand finishes the short outward slide, then
# takes the full-panel up. The right can flick out in between.
e.air(27.375, 9, 'AUR')

# 19: hold both flicks up to the next chord.
e.line(19.5, 0, 20, 0)
e.line(19.5, 9, 20, 11)
# 29 and 31: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((29.375, 13, 8), (31.375, 4, 0)):
    e.line(m, x, m+0.25, y)
save(e, 11, 29)
