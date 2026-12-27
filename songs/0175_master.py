"""拝啓ドッペルゲンガー MASTER"""
from song import *
e = start()
# 20.5: the outer taps switch sides at each chord. The other hand
# flicks from the centre, L-R-L, with 497 ms between the left lifts.
# This is the same hand order as the two slide releases at 44.
e.air(20.5, 7, 'AUL')
e.air(20.6875, 7, 'AUR')
# 60 and 105.5-107.25: keep the small alternating waves and the
# two tracks swapping the wave and the stepped figure halfway through.

# 28: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(28.75, 0, 29)
e.line(28.75, 8, 29, 8)
# 32: keep both hands up from the lifts to the next pair of hits.
e.line(32.75, 0, 33, 0)
e.line(32.75, 12, 33, 12)
# 37: open out from the paired flicks to the next chord.
e.line(37.5, 3, 38, 0)
e.line(37.5, 8, 38, 12)
# 47: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(47.5, 12, 47.75, 12)
# 58 and 62: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((58.25, 4, 0), (58.25, 12, 7), (62.25, 0, 5), (62.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 91: open out from the paired flicks to the next chord.
e.line(91.375, 0, 91.75, 0)
e.line(91.375, 8, 91.75, 12)
save(e, 175, 33)
