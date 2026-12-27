"""エゴロック MASTER"""
from song import *
e = start()
# m20.75. Left releases the curve, then starts the next one
# 133 ms later as right lifts on the separate gold tap.
e.long(20.75, 8, end=True).air = 'AIR'

# m26.75 and 27.25. The two triples alternate hands. Keep
# the outside flick in each, with 267 ms between the two
# lifts by the same hand.
e.air(26.875, 13, 'AUR')
e.air(27.375, 2, 'AUL')

# m58.5 and 59.875. Keep both fields of rapid pulses, the
# first on the right and the second covering the full width.
# m99. Keep the crossed start and later steps as one pair.

# 4 and 12: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((4.5, 0, 4), (12.5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 45 and 91: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(45.875, 0, 11, 46.125, 4)
e.land_pair(91.875, 0, 11, 92.125, 4)
# 47 and 93: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((47.875, 0, 3), (93.875, 12, 11)):
    e.line(m, x, m+0.375, y)
# 63, 64 and 65: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((63.25, 8, 9), (64.25, 4, 3), (64.75, 0, 5), (65.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 80: open out from the paired flicks to the next chord.
e.line(80.5, 0, 80.75, 0)
e.line(80.5, 8, 80.75, 8)
# 89: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(89.75, 12, 90, 12)
save(e, 225, 31)
