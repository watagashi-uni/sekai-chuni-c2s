"""DAYBREAK FRONTLINE MASTER"""
from song import *
e = start()
# 4: lift off the long arc and follow the left hand back to
# its next head. 8: the right accent lands one lane group in.
e.long(4.25, 0).ex = True
e.line(4, 5, 4.25, 0)
e.kind(8, 12, 'CHR')
e.line(8, 12, 8.25, 7)

# 25-26 and 29: one hand takes the outward curve while the
# other comes back from its up to strike the middle.
e.kind(29, 11, 'CHR')
for m, x in ((25, 0), (26, 12), (29, 11)):
    e.line(m, x, m+.1875, 5)

# 72: preserve the entire widening wave. Its tail and the
# adjacent tap turn into two lifts before the final staircase.
e.kind(72, 5, 'CHR')
e.line(72, 5, 72.25, 0)
e.line(72, 11, 72.25, 11)

# 37: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(37.5625, 0, 37.8125, 4)
save(e, 253, 29)
