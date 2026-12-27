"""天使のクローバー MASTER"""
from song import *
e = start()
# m16.625 and 24.625. Alternate the up between the two
# half-width pairs. Both hands have a ground hit each time.
# m76.75. Two continuous slides draw the four leaves, with no
# fresh head at the waist. At 77.5 the lobes change hands
# beside a separate run of taps. Keep both pulses at m80.

# 14 and 16: bring each raised hand back on its next hit after the gap.
for m, x, y in ((14, 8, 12), (14.375, 4, 3), (16, 4, 0), (16.375, 8, 8), (16.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 14: hold both slide releases up to the next chord.
e.line(14.875, 3, 15.25, 4)
e.line(14.875, 9, 15.25, 12)
# 33 and 35: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((33.25, 0, 0), (33.75, 11, 8), (35.25, 11, 12), (35.75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 80: open out from the paired flicks to the next chord.
e.line(80.5, 0, 81, 0)
e.line(80.5, 8, 81, 12)
save(e, 112, 31)
