"""シャンティ MASTER"""
from song import *

e = start()
# m64.25: keep the stop on the full-width lift. It is clear
# of the two neighbouring attacks. m72-74: the right hand
# stays on the waves through four separate left entries.
# m75.625: pick up the next diagonal across the centre line.

# 6: hold both slide releases up to the next chord.
e.line(6.625, 0, 7, 0)
e.line(6.625, 12, 7, 11)
# 7: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(7.5, 11, 7.75, 11)
# 9: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(9.625, 0, 9.875, 4)
e.line(9.625, 12, 9.875)
# 53 and 54: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((53, 12, 8), (54, 0, 4)):
    e.line(m, x, m+0.25, y)
# 59 and 67: carry the centre slide releases across the gaps to the
# next taps.
for m in (59.75, 67.75):
    e.line(m, 5, m+0.25, 5)
save(e, 276, 30)
