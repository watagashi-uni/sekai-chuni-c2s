"""Voices MASTER"""
from song import *

e = start()
# m74-76: the two arcs have separate heads on adjacent keys.
# m88-89: the free hand lifts beside the sliding hand. Keep
# the full crossover from m92.25 to both tips at m96.

# 17-28: bring each raised hand back on its next tap after the gap.
for m, x in ((17.5, 12), (20, 12), (24, 0), (28, 11)):
    e.line(m, x, m+0.25, x)
# 48 and 84: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((48.75, 11, 12), (84.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 236, 30)
