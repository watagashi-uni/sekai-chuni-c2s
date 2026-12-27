"""カナデトモスソラ MASTER"""
from song import *
e = start()

# m49: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(49, 4, 49.25, 5)
e.line(49, 8, 49.25, 8)
e.line(52.5, 0, 52.75)
e.line(52.5, 13, 52.75, 8)

# 13: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(13.75, 13, 14.25, 11)
# 15: carry the left flick straight up to the next tap.
e.line(15, 0, 15.5, 0)
# 24, 37 and 45: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((24, 8, 12), (24.5, 4, 0), (37, 8, 12), (45, 4, 0)):
    e.line(m, x, m+1/6, y)
# 37, 45, 51 and 52: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((37.5, 12, 8), (45.5, 0, 4), (51.5, 13, 8), (52, 0, 5)):
    e.line(m, x, m+0.25, y)
# 38: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(38, 0, 38+1/6)
e.line(38, 12, 38+1/6, 8)
save(e, 149, 27)
