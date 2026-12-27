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

# 20 and 28: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((20.75, 0), (28.75, 12)):
    e.line(m, x, m+0.25, x)
# 26: carry the left flick inwards to the next tap.
e.line(26.875, 5, 27.125, 7)
# 32 and 34: hold both lifts up to the next chord.
for m, x, y in ((32.5, 4, 0), (32.5, 8, 7), (34.5, 0, 3), (34.5, 8, 11)):
    e.line(m, x, m+0.25, y)
save(e, 125, 29)
