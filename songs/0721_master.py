"""あいしていたのに MASTER"""
from song import *
e = start()

# m13-15: the overlaid traces belong to the short holds.
for m, x in ((13.25, 0), (14.25, 9), (15.25, 1)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'
for m, x in ((15.125, 13), (15.375, 7), (15.5, 4)):
    e.cut(m, x)
# m16: strike both halves and follow their narrowing edges.
for x in (0, 8):
    e.follow(16.75, x)

# m28.25: carry the lifts across the gap to the next keys.
e.kind(28.25, 0, 'CHR')
e.line(28.25, 0, 28.375, 0)
e.kind(28.75, 0, 'CHR')
e.line(28.75, 0, 28.875, 4)
e.kind(29.25, 0, 'CHR')
e.line(29.25, 0, 29.375, 0)
e.line(29.75, 0, 30, 0)
save(e, 721, 27)
