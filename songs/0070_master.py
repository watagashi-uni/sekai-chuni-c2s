"""メルティランドナイトメア MASTER"""
from song import *
e = start()
# 58: three ups 0.21 s apart, left, right, left. The draft thins
# the middle one, but the other hand has the tap beside it.
e.air(58.75, 8)

# 17 and 35: both hands go up on the last hit of the phrase and
# come down together, with nothing in between.
for m, x, m2, y in ((17.6875, 0, 18, 5), (17.6875, 13, 18, 12), (35.375, 0, 35.625, 5), (35.375, 12, 35.625, 11)):
    e.line(m, x, m2, y)
    tip, (t, cell, w) = e.c.lines[-1].points, e.any(m2, y)[:3]
    if tip[-1][1] < cell or sum(tip[-1][1:3]) > cell + w: tip[-1] = (t, cell, w, *tip[-1][3:])
save(e, 70, 28)
