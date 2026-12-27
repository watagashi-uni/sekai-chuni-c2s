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

# 4: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(4.6875, 0, 4.875, 4)
e.line(4.6875, 8, 4.875)
# 8: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(8.6875, 0, 9)
e.line(8.6875, 13, 9, 12)
# 18: carry the left flick straight up to the next tap.
e.line(18.75, 3, 19, 3)
# 27 and 31: alternate the slide releases over the rests, starting on
# the left.
for m, x, y in ((27.375, 0, 0), (31.375, 12, 13)):
    e.line(m, x, m+0.25, y)
# 28 and 32: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28, 12, 9), (32, 0, 4)):
    e.line(m, x, m+0.25, y)
# 54: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(54.875, 12, 55.1875, 8)
save(e, 70, 28)
