"""＊ハロー、プラネット。 MASTER"""
from song import *
e = start()
# 40-41: relay the lifted hand into the next outside hit as
# the other takes its hold. Each rest is exactly 300 ms.
for m, x, y in ((40, 5, 1), (40.375, 13, 13),
                (40.75, 5, 5), (41.125, 9, 13)):
    e.line(m, x, m+.1875, y)
# 53: the moving right edge can brush the adjacent left hit.
e.kind(53.125, 6, "CHR")
save(e, 118, 29)
