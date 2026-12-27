"""YY MASTER"""
from song import *
e = start()
# 1: keep the first two-hand up 244 ms before the second,
# then bring the arms down in order for the right-to-left run.
for x in (0, 8):
    e.air(1, x)
for x, b, y in ((12, 1.375, 12), (0, 1.4375, 8)):
    e.kind(1.125, x, 'CHR')
    e.line(1.125, x, b, y)

# 9 and 13: the left accent rises with the right slide tip.
# Land on the two new heads, then on the staggered narrow taps.
for x in (0, 8):
    e.long(9.375, x).ex = True
for m, b, y, d in ((9.125, 9.375, 0, 9.375), (13, 13.375, 5, 13.4375)):
    e.kind(m, 0, 'CHR')
    e.line(m, 0, b, y)
    e.line(m, 5, d, 8)
e.kind(10.625, 0, 'CHR')
e.line(10.625, 0, 10.8125, 5)

# 41: return one hand at a time from the two outward arcs.
e.line(41, 0, 41.1875, 5)
e.line(41, 12, 41.25, 13)

# 44: the middle of the 61 ms trill touches the right edge
# of the two-panel left tap under a three-panel finger.
e.kind(44 + 23/32, 9, 'CHR')

# 6: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(6, 12, 6.25, 9)
# 37: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(37.25, 0, 37.4375, 0)
# 47 and 48: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((47, 8, 8), (47.25, 0, 4), (47.5, 8, 8), (47.75, 0, 4), (48.25, 0, 4)):
    e.line(m, x, m+0.125, y)
# 65 and 69: bring both hands in from the outer lifts to the narrower
# chord.
for m in (65, 69):
    e.line(m, 0, m+0.125, 4)
    e.line(m, 12, m+0.125, 9)
save(e, 266, 29)
