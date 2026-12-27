"""SAIRAI MASTER"""
from song import *
e = start()

# m15: carry the lifts across the gap to the next keys.
e.line(15, 4, 15.125, 4)
e.kind(16.5, 4, 'CHR')
e.line(16.5, 4, 16.625, 4)
e.kind(18, 4, 'CHR')
e.line(18, 4, 18.125, 4)
e.kind(19.5, 0, 'CHR')
e.line(19.5, 0, 19.625, 0)

# 9 and 12: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((9, 0, 0), (12, 11, 12)):
    e.line(m, x, m+0.125, y)
# 23, 28, 29 and 39: carry the centre flicks across the gaps to the
# next hits.
for m, x, y in ((23.875, 5, 0), (28.5, 4, 4), (29.875, 4, 5), (39.5, 5, 8)):
    e.line(m, x, m+0.125, y)
# 36: carry the right flick straight up to the next tap.
e.line(36, 11, 36.125, 12)
save(e, 747, 27)
