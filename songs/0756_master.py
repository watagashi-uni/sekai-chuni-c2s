"""Gimme more! MASTER"""
from song import *
e = start()

# m45.125: Keep the source lifts on the original hits and releases.
e.air(45.125, 5, 'AIR')
e.air(51.375, 4, 'AUR')
e.air(51.5, 7, 'AUR')
e.air(55.375, 9, 'AUR')
e.air(55.5, 7, 'AUR')

# m14.125: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14.125, 3, 14.375, 0)
e.line(14.125, 9, 14.375, 7)
e.line(16.125, 0, 16.375)
e.line(16.125, 7, 16.375, 8)

# 2 and 29: carry the right-hand flicks to the next taps while the left
# hand takes the offbeats.
for m, x, y in ((2, 11, 8), (2.5, 11, 7), (29.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 4: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(4.75, 0, 4.875, 4)
# 26: open out from the paired slide releases to the next chord.
e.line(26.25, 3, 26.375, 0)
e.line(26.25, 9, 26.375, 12)
# 26: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(26.6875, 0, 27, 0)
e.line(26.6875, 11, 27)
# 28: carry the left flick straight up to the next tap.
e.line(28.75, 0, 29, 0)
# 29 and 46-54: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.75, 0, 4), (46.75, 8, 8), (50.75, 0, 4), (52.75, 11, 8), (54.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 42: hold both slide releases up to the next chord.
e.line(42, 4, 42.25, 0)
e.line(42, 8, 42.25, 8)

# 13-16: one arm carries over while the tap on the other side starts
# its own arc. At 14.375 both land and move right. Enter from the
# outside again at 17.5 and 18.5.
e.lead_in(13.9375, 5, 6, 3, side='L')
e.lead_in(14.375, 0, 6, 3, side='L')
e.lead_in(14.375, 7, 6, 9, side='R')
e.lead_in(15.9375, 7, 6, 9, side='R')
e.lead_in(17.5, 0, 6, 3)
e.lead_in(18.5, 9, 6, 7)
save(e, 756, 28)
