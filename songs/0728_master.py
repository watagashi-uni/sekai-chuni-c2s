"""スターダストレイン MASTER"""
from song import *
e = start()
e.flow()

# m20.75: carry the lifts across the gap to the next keys.
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21, 5)

# m28.5: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(28.5, 0).ex = True

# 6-12: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((6.5, 0, 4), (8.5, 11, 9), (10.5, 11, 9), (12.5, 0, 4)):
    e.line(m, x, m+0.125, y)
# 7: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(7.5, 3, 7.8125, 5)
# 13-16: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((13, 11, 7), (14, 0, 4), (15, 11, 8), (16, 0, 3)):
    e.line(m, x, m+0.1875, y)
# 17: keep the right hand up from the flick to the next tap while the
# left plays the run.
e.line(17, 11, 17.375, 8)
# 37 and 41: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((37, 11, 8), (41, 0, 3)):
    e.line(m, x, m+0.25, y)
# 45: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(45, 0, 45.25, 0)
# 49: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(49.75, 0, 12, 49.875, 4)

# 28.625: the common tip already covers the first trace. The remaining
# four move to the rightmost flick in one stroke.
e.flicks(28 + 21/32, 1/32, 'RRRR')

# 22: keep the second arm down through the two side changes while the
# first follows its own path. At 23 take the three new attacks from
# alternating sides into the overlapping arcs.
e.lead_in(22, 8, 6, 3)
e.lead_in(22.1875, 0, 6, 8, tail=True)
e.lead_in(22.375, 8, 6, 3, tail=True)
for m, x in ((23, 8), (23.1875, 0), (23.375, 8)):
    e.lead_in(m, x, 6, 5)
save(e, 728, 27)
