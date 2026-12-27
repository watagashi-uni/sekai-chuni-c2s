"""KING MASTER"""
from song import *

e = start()
# m39: the centre tap under the returning slide gets an ExTAP.
# Keep the full-width flashes at m43.5 and 45.5, both crossing
# sweeps at m69, and the four moving staircases at m88-91.

# 5 and 9: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((5.25, 0), (9.25, 12)):
    e.line(m, x, m+0.25, x)
# 9, 10 and 14: alternate the releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((9.75, 0, 0), (10, 12, 8), (14, 0, 4)):
    e.line(m, x, m+0.25, y)
# 10, 13 and 14: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((10.5, 0), (13.75, 12), (14.5, 12)):
    e.line(m, x, m+0.25, x)
# 25, 81 and 85: hold both lifts up to the next chord.
for m, x, y in ((25.75, 0, 0), (25.75, 8, 13), (81.75, 0, 0), (81.75, 12, 12), (85.75, 0, 0),
                (85.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 49-60: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((49.25, 4, 0), (53.25, 8, 12), (54.5, 12, 9), (56.5, 0, 3), (58, 0, 0), (60, 8, 8),
                (60.5, 4, 0)):
    e.line(m, x, m+0.25, y)
save(e, 138, 30)
