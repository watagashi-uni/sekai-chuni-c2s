"""エターナルアリア MASTER"""
from song import *

e = start()
# m40.875 and 48.5: keep the alternating inner edge of the
# first pair and the sudden width swaps of the second pair.
# m51.25: the left strip opens to full width, then closes
# on the same side. Keep the left hand on the first three
# keys throughout. The right plays the real centre hold at
# m51.5 and lifts at m52, while the wide strip continues.
# m85.75-87.5: both pulsing edges keep their original timing.

# 12: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(12, 11, 12.25, 12)
# 16: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(16, 0, 16.25, 0)
# 19: open out from the paired slide releases to the next chord.
e.line(19.25, 3, 19.5, 0)
e.line(19.25, 8, 19.5, 12)
# 57: alternate the flicks over the rests, starting on the right.
for m, x in ((57, 8), (57.5, 0)):
    e.line(m, x, m+0.5, x)
# 58: carry the right flick outwards to the next tap.
e.line(58, 8, 58.25, 12)
# 58 and 59: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((58.75, 11, 12), (59.75, 11, 11)):
    e.line(m, x, m+0.25, y)
save(e, 364, 30)
