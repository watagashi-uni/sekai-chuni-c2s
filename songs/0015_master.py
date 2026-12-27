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

# 9: hold both flicks up to the next chord.
e.line(9.875, 0, 10.125, 0)
e.line(9.875, 12, 10.125, 7)
# 25: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(25, 0, 25.25, 4)
save(e, 15, 30)
