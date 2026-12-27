"""ミルククラウン・オン・ソーネチカ MASTER"""
from song import *

e = start()
# m4 and 6: the two slides arrive in the centre from opposite
# sides. Restore the opening right flick and the first (left)
# release. The right hand has 471 ms between its two lifts.
for m in (4, 6):
    e.air(m + 7/16, 13, 'AUR')
    e.long(m + 9/16, 7, end=True).air = 'AUL'
# m27: five quick swipes; keep the last three lifts. Likewise
# leave the last lift of the same-hand repeats at m42 and 57.

# 11, 41 and 43: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((11.5, 11, 11), (11.75, 0, 1), (41.375, 11, 8), (43, 0, 5)):
    e.line(m, x, m+0.125, y)
# 17 and 19: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((17.625, 0, 4), (19.625, 11, 8)):
    e.line(m, x, m+0.3125, y)
# 34-38 and 44-45: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((34.5, 0, 3), (34.75, 3, 5), (38.5, 11, 11), (38.75, 8, 8), (44.25, 11, 13),
                (45, 0, 0)):
    e.line(m, x, m+0.125, y)
# 44 and 45: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((44.625, 8, 8), (45.375, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 107, 30)
