"""Fondant Step MASTER"""
from song import *
e = start()
# m1: follow the guide on the floor from the non-flick head.
e.ground()

# 2.125: mirror the outward stroke from 1.75. Both traces
# lead left from the centre into the new gold hold.
e.flicks(2.125, 1/96, 'LL')

# m41.75: carry the lifts across the gap to the next keys.
e.line(41.75, 0, 42, 0)
e.line(41.75, 5, 42, 5)
e.kind(49.75, 1, 'CHR')
e.line(49.75, 1, 50, 0)
e.line(49.75, 8, 50, 12)

# m15/19: stay at the edge after the crossing. The six
# traces share a lane while the opposite hand keeps tapping.
for m, x in ((15, 0), (19, 13)):
    e.follow(m, x)

# 23 and 24: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((23.25, 12, 8), (23.75, 0, 4), (24.25, 12, 8), (24.75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 25: alternate the slide releases over the rests, starting on the
# left.
for m, x in ((25.25, 5), (25.75, 8)):
    e.line(m, x, m+1/6, x)
# 37: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(37.75, 0, 38+1/6)
e.line(37.75, 11, 38+1/6, 8)
# 61, 62 and 63: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((61.25, 0, 3), (62.25, 11, 8), (63.25, 0, 1)):
    e.line(m, x, m+0.25, y)
# 64: carry the right flick straight up to the next tap.
e.line(64.25, 8, 64.5, 11)
# 66: carry the right flick outwards to the next tap.
e.line(66.25, 8, 66.5, 11)

# 43-44 and 47: enter each curve from the tap just before its trace
# head. The lifted releases alternate on their original beats.
for m, x, ticks, y in ((43+2/3, 5, 4, 11), (43+11/12, 0, 4, 5), (44.75, 5, 4, 3),
                       (47+2/3, 7, 8, 12)):
    e.lead_in(m, x, ticks, y)
save(e, 618, 26)
