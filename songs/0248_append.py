"""バグ APPEND"""
from song import *
e = start()
# 21.5: the right hand flicks two keys at once, the left two more an 1/8 on; the draft counted the
# left one's inner key as the right hand's and kept one AIR of the pair. Both have theirs, as at 25.5.
e.air(21.5, 13, 'AUR')
# 32.75: from a plain TAP to the other edge and back, a trace every 0.04 s: swept along the floor,
# like the same sweeps at 34 and 35. A SLIDE from the TAP (draft), no AIR line.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(32.75)]
save(e, 248, 31)
