"""ローリンガール MASTER"""
from song import *
e = start()
# m19.5 and 23.5. The near-simultaneous tails flick in
# the same direction but belong to different hands. Keep
# both lifts and the staggered ends of the paired curves.
# m95.5. The ring closes just 154 ms before a double outward
# flick. Both hands stay down until that last pair.

# 15: carry the left slide release outwards to the next tap.
e.line(15.75, 5, 16, 0)
# 34, 84 and 85: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((34.875, 0, 4), (84.5, 0, 0), (85.5, 11, 11)):
    e.line(m, x, m+0.25, y)
# 44-46 and 88-89: sustain the slide releases over the long notes on
# the other side. Land on the next tap for that hand.
for m, x in ((44.875, 12), (46.875, 0), (88.5, 0), (89.5, 12)):
    e.line(m, x, m+0.25, x)
# 50 and 66: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x in ((50.25, 0), (66.875, 12)):
    e.line(m, x, m+0.25, x)
# 70 and 86: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((70.875, 0), (86.875, 12)):
    e.line(m, x, m+0.25, x)
save(e, 113, 31)
