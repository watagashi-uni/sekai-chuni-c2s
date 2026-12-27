"""星を探して♭♭ MASTER"""
from song import *
e = start()
# m3: follow the guide on the floor from the non-flick head.
e.ground()

# m16: both hands already slide inward through these traces
# on the crossing pair. Lift only at the two outer releases.
e.cut(16.5, 0)
e.cut(16.5, 11)

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 17, 0)
e.line(16.75, 11, 17)
e.kind(32 + 1/12, 5, 'CHR')
e.line(32 + 1/12, 5, 32.25, 0)
e.kind(32 + 1/12, 12, 'CHR')
e.line(32 + 1/12, 12, 32.25, 7)
e.kind(32 + 1/3, 0, 'CHR')
e.line(32 + 1/3, 0, 32.5, 5)
e.kind(32 + 1/3, 7, 'CHR')
e.line(32 + 1/3, 7, 32.5, 12)

# 21 and 25: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((21, 11), (25, 0)):
    e.line(m, x, m+1/6, x)
# 22 and 26: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((22.5, 11, 12), (26.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 24: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(24+7/12, 0, 24+17/24, 4)
# 24: alternate the flicks over the rests, starting on the right.
for m, x, y in ((24.75, 12, 11), (24+5/6, 1, 3), (24+11/12, 9, 11)):
    e.line(m, x, m+1/12, y)

# 20.75: the second pair of swipes repeats the outward answer at
# 20.5. One stroke per guide covers the inner dot on its way out.
e.add('FLK', 20.75 + 1/96, 9, 7, flick='R')
e.add('FLK', 20 + 324/384, 0, 7, flick='L')
save(e, 761, 27)
