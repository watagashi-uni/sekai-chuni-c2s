"""テオ MASTER"""
from song import *
e = start()
# m41 and 49. The outer slide ends 0.162 s before the double
# flick. Release it on the ground and lift both on the accent.
# m56.25 and 60-61. Keep the paired zigzags and all ten short
# holds. Alternating the tails gives each hand 0.324 s per lift.
# m63.875 and 65.875. Keep the taps, saving the two lifts for
# the outward chord on the next downbeat.

# 7: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(7.875, 0, 8.125, 4)
# 21-29: bring each raised hand back on its next tap after the gap.
for m, x, y in ((21.375, 12, 11), (23.75, 12, 11), (25, 0, 0), (29.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 38, 39 and 40: alternate the hold releases, starting on the right.
# Leave the offbeats to the opposite hand.
for m, x in ((38.25, 12), (38.75, 0), (39.25, 12), (39.75, 0), (40.25, 12)):
    e.line(m, x, m+0.25, x)
# 41 and 49: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((41.375, 0, 4), (41.375, 12, None), (49.375, 0, None), (49.375, 12, 8)):
    e.line(m, x, m+0.25, y)
save(e, 3, 32)
