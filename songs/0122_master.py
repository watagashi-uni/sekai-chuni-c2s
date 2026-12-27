"""ポジティブ☆ダンスタイム MASTER"""
from song import *
e = start()
# m39.875. The five little stars are alternating short
# slides. Each one has its own head and release.
# m51.625. Both hands can alternate on the six-key centre
# hits, then separate for the two short outward strips.
# m70.875. Keep both rippling strips through all six cycles.

# 9-16: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x, y in ((9.375, 0, 0), (9.875, 0, 4), (11.375, 12, 12), (11.875, 12, 8), (13.375, 0, 0),
                (13.875, 12, 12), (15.875, 0, 3), (16.125, 11, 11)):
    e.line(m, x, m+0.25, y)
# 39: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(39.5, 11, 39.875, 11)
# 40: carry the left flick outwards to the next tap.
e.line(40.5, 1, 41, 0)
# 45, 73 and 81: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((45, 0), (73, 0), (81, 11)):
    e.line(m, x, m+0.25, x)
save(e, 122, 31)
