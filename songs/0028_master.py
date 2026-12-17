"""ドクター＝ファンクビート MASTER"""
from song import *
e = start()
# m10 and 74.5. The widening centre ups alternate hands. Start
# opposite the short hold, then fit each outside tap in before the
# next up on its side. Each hand has 0.4 s between lifts.
for first in (10.0625, 74.5625):
    for i in range(3):
        e.air(first + i/8, 7)

# m27-28. The two right flicks and then the two left flicks are
# only 0.2 s apart on the same hand. Keep the last in each pair.

# m59.5. Eight alternating attacks 0.1 s apart, starting left.
# Lift once per hand at each end, leaving the four middle taps
# on the ground so neither hand has to lift again after 0.2 s.
e.air(59.5625, 8, 'AUR')
e.air(59.875, 6, 'AUL')

# m52 and 67.5. Keep the short and long shaking slides intact.
# At 66.6875 the three inward slide tails alternate R-L-R, so
# all three outward flicks have a free hand.
save(e, 28, 32)
