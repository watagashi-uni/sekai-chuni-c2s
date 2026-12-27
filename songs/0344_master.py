"""脳内革命ガール MASTER"""
from song import *
e = start()
# m0 and 4. Keep all the slow bends of the narrow edge
# strips beside the other hand's taps.
# m59.25 and 103.25. The two lobes have different starts
# but finish together. Keep their lifts and the alternating
# directions of the broad flicks at 61 and 63.
# m73.75. Keep the small centre tap clear of the moving edge.

# 8 and 12: alternate the flicks over the rests, starting on the right.
for m, x, y in ((8, 8, 12), (12, 0, 0)):
    e.line(m, x, m+0.25, y)
# 46: alternate the flicks over the rests, starting on the right.
for m, x in ((46, 8), (46.25, 0), (46.5, 8)):
    e.line(m, x, m+0.25, x)
# 55 and 99: alternate the slide releases over the rests, starting on
# the right.
for m, x, y in ((55.25, 8, 11), (99.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 72: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(72, 0, 72.25)
e.line(72, 11, 72.25, 8)
# 76: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(76, 0, 76.5)
e.line(76, 8, 76.5, 8)
save(e, 344, 31)
