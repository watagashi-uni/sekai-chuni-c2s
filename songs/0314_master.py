"""陽だまりのセツナ MASTER"""
from song import *
e = start()
# 44-45 and 56-57: a pair of strips swings out, is flicked up and
# half a bar of rest follows, twice in a row. Both hands stay up over
# it and come down on the next pair.
for m, x, y, n, v in ((44.25, 0, 0, 13, 13), (45, 5, 0, 8, 8),
                      (56.25, 7, 7, 12, 11), (57, 0, 0, 4, 8)):
    e.line(m, x, m+.5, y)
    e.line(m, n, m+.5, v)
save(e, 314, 28)
