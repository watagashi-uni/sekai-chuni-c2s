"""ももいろの鍵 MASTER"""
from song import *
e = start()
# m24.125. Keep the tap beside the outer edge of the turn.
# m35.5. Right repeats on gold while left stays on the curve,
# then takes its lift as the new right slide starts.
# m57. Keep the short holds separate through the return,
# with the adjacent taps exactly at the releases.
# m77.875. Right and left take the two close ups in turn.

# 32, 36 and 88: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((32.75, 0, 0), (36.5, 0, 3), (88, 8, 13)):
    e.line(m, x, m+0.25, y)
# 33: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(33.75, 0, 34, 0)
e.line(33.75, 11, 34)
# 34: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(34+2/3, 4, 35)
e.line(34+2/3, 8, 35, 11)
# 60: alternate the flicks over the rests, starting on the left.
for m, x, y in ((60, 0, 3), (60.5, 12, 9)):
    e.line(m, x, m+1/6, y)
# 61-66: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((61.5, 13, 8), (62.5, 0, 5), (65.5, 0, 5), (66.5, 8, 8)):
    e.line(m, x, m+0.375, y)
save(e, 308, 31)
