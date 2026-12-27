"""深海少女 MASTER"""
from song import *
e = start()

# m61.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(61.5, 0, 61.75, 4)
e.line(61.5, 8, 61.75)
e.kind(74.75, 0, 'CHR')
e.line(74.75, 0, 75, 5)
e.kind(74.75, 12, 'CHR')
e.line(74.75, 12, 75, 8)
# 75.5: both hands still fall inside the narrower hit at 75.75. Land
# together on that one beat.
e.land_pair(75.5, 0, 8, 75.75, 8)

# 18: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(18.75, 12, 19, 12)
# 19: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(19.5, 12, 19.75, 8)
# 21, 33 and 73: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((21, 12, 12), (33, 12, 8), (33.375, 0, 4), (73.75, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 34: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(34.125, 4, 34.375, 0)
# 78: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(78, 4, 78.375, 4)
# 78: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(78.375, 8, 78.5625, 8)
save(e, 258, 27)
