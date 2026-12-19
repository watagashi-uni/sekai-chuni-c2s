"""drop pop candy MASTER"""
from song import *

e = start()

# m0.75/29/33: both lifts of the same hand would be only
# 231 ms apart. Keep the alternating taps and short holds,
# lifting at the free-hand strikes as in the draft.

# m39: the accents switch hands on the centre UP. Mirror
# the second half of the bar, 462 ms between lifts per hand.
e.air(39.125, 10)
e.air(39.25, 6)

# m44/46: both hands stay on the original interlocking loops.
save(e, 15, 30)
