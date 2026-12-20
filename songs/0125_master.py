"""ボッカデラベリタ MASTER"""
from song import *
e = start()
# 18: hold the up until the returning right tap beside the slide.
e.kind(18.875, 11, 'CHR')
e.line(18.875, 11, 19.125, 8)

# 22 and 30: both arcs release together. The left hand stays at
# the edge while the right comes back to the inside of the chord.
for m in (22.5, 30.5):
    e.line(m, 1, m+.25, 1)
    e.line(m, 13, m+.25, 8)

# 52: the four outer swipes use alternating hands.
e.air(52.5, 6, 'AUL')
save(e, 125, 29)
