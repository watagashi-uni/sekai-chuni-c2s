"""Calc. MASTER"""
from song import *

e = start()
# m45.25: two outward chords 173 ms apart; lift off the latter.
# m56-69: keep the full waves and let the free hand play the
# side accents. m101.875: the tap beside the tip and the next
# right tap are separate notes before the last left slide.

# 9-14: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x in ((9, 0), (11, 12), (12, 0), (14, 12)):
    e.line(m, x, m+0.25, x)
# 13: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(13, 0, 13.25, 0)
# 56-68: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x in ((56.5, 12), (58.5, 12), (60.5, 12), (64.5, 0), (66.5, 0), (68.5, 0)):
    e.line(m, x, m+0.5, x)
# 59 and 67: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((59.5, 12, 8), (67.5, 0, 4)):
    e.line(m, x, m+0.5, y)
save(e, 243, 30)
