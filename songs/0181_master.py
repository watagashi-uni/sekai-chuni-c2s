"""愛して愛して愛して MASTER"""
from song import *
e = start()
# An early chart: every head, end, rest and lift is where PJSK has it,
# and no lift leads into a rest long enough for the air.

# 19: carry the right flick inwards to the next tap.
e.line(19.125, 9, 19+1/3, 8)
# 25: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(25.125, 0, 25.3125, 4)
# 30 and 33: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((30, 0), (33, 12)):
    e.line(m, x, m+0.125, x)
# 30, 31 and 33: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((30.375, 12), (31.875, 0), (33.375, 0)):
    e.line(m, x, m+0.125, x)
# 48 and 49: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((48.375, 12), (49.125, 0)):
    e.line(m, x, m+0.125, x)
save(e, 181, 28)
