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
save(e, 175, 33)
