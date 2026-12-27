"""地球最後の告白を MASTER"""
from song import *
e = start()
# m20.5. The centre flick swaps hands as the outer tap
# changes sides. Left takes the first lift, right the second.
e.air(20.5, 7, 'AUL')

# m53-55. The outer shakes are real slides with the flick
# on the opposite side. Keep all their changes of direction.
# m68.125 and 68.625. The hits just touch the two curves in
# the source. Keep their inside edges clear of the arcs.
# m91. The closing braid stays on the ground to the release.

# 37-43: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((37.25, 12, 8), (38.25, 0, 4), (41.25, 12, 8), (42.25, 0, 4), (42.75, 0, 4),
                (43.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 37, 38 and 41: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((37.75, 12, 12), (38.75, 0, 4), (41.75, 12, 8)):
    e.line(m, x, m+0.375, y)
# 39 and 40: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((39.25, 12, 8), (40.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 70: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(70.25, 0, 70.625, 0)
e.line(70.25, 11, 70.625)
# 71: hold both flicks up to the next chord.
e.line(71, 0, 71.25, 0)
e.line(71, 11, 71.25, 7)
# 82: open out from the paired slide releases to the next chord.
e.line(82.75, 0, 83, 0)
e.line(82.75, 8, 83, 12)
save(e, 154, 31)
