"""バグ MASTER"""
from song import *
e = start()
# m13.5 and 17.5. The outside hand flicks first. The hand
# tapping the middle can flick back across the wide hit, so the
# two lifts 0.161 s apart are on different hands.
e.air(13.5, 2, 'AUL')
e.air(17.5, 13, 'AUR')

# m57.5. The narrow oscillation is one short slide. Preserve all
# its turns. At m60.5 and 64.5 the outside taps change sides.
# Give each centre flick to the hand opposite the outside tap.
e.air(60.5, 6, 'AUL')
e.air(64.5, 9, 'AUR')

# 2 and 18: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((2.75, 0, 5), (2.75, 11, 12), (18.5, 0, 0), (18.5, 12, 11)):
    e.line(m, x, m+0.25, y)
# 13 and 17: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(13.875, 0, 11, 14.125, 0)
e.land_pair(17.875, 0, 11, 18.125, 0)
# 28, 30 and 76: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((28.5, 4, 4), (28.5, 8, 8), (30.5, 4, 0), (30.5, 8, 12), (76.75, 0, 0),
                (76.75, 12, 11)):
    e.line(m, x, m+0.25, y)
# 69: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(69.5, 0, 69.875, 0)
e.line(69.5, 9, 69.875)
save(e, 248, 32)
