"""ラムネ MASTER"""
from song import *
e = start()
# m65.5: follow the guide on the floor from the non-flick head.
e.ground()

# m21.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(21.25, 3, 'CHR')
e.line(21.25, 3, 21.75, 0)
e.kind(21.25, 11, 'CHR')
e.line(21.25, 11, 21.75, 13)
e.line(24.25, 5, 24.75)
e.line(24.25, 8, 24.75, 8)
e.line(25.25, 5, 25.75, 5)
e.line(25.25, 8, 25.75, 8)

# 13, 15 and 17: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((13.75, 8, 12), (15.75, 0, 0), (17.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 19: keep both hands up from the flicks to the next pair of hits.
e.line(19.75, 0, 20, 0)
e.line(19.75, 8, 20, 11)
# 29 and 31: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((29.375, 0, 0), (31.375, 11, 12)):
    e.line(m, x, m+0.375, y)
# 35: carry the left flick straight up to the next slide.
e.line(35.75, 0, 36, 0)
# 43: keep both hands up from the flicks to the next pair of hits.
e.line(43.5, 4, 44, 3)
e.line(43.5, 8, 44, 8)
# 92-98: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((92.75, 0, 0), (94.75, 8, 8), (96.75, 0, 0), (98.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 97: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(97.75, 0, 98, 0)
save(e, 702, 28)
