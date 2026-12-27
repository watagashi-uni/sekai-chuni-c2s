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

# 6: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(6, 11, 6.25, 11)
# 10: carry the left flick inwards to the next slide.
e.line(10, 3, 10.25, 5)
# 14: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(14, 0, 14.4375, 5)
save(e, 118, 29)
