"""ヴィラン MASTER"""
from song import *
e = start()
# 5 and 7: stay up through the other hand's oscillation,
# returning to the outer keys on the tap or the new slide.
e.kind(5.75, 11, 'CHR')
e.line(5.75, 11, 6, 13)
e.kind(7.75, 3, 'CHR')
e.long(8, 1).ex = True
e.line(7.75, 3, 8, 1)

# 28: the left up returns while the right finishes moving.
e.line(28, 1, 28+5/24, 1)

# 36 and 40: trade inside and outside on each answer. One hand
# goes outward in the air as the opposite arc comes to the middle.
for m, xs in ((36, (5, 7, 5)), (40, (7, 5, 7))):
    for i, x in enumerate(xs):
        t = m+i/4
        e.kind(t, x, 'CHR')
        e.line(t, x, t+5/24, 12 if x == 5 else 1)
# 26 and 54-55: the outgoing arcs brush these three return
# attacks with a late hand. Keep the original short gaps.
e.kind(26.875, 13, "CHR")
e.long(54.75, 9).ex = True
e.kind(55.875, 9, "CHR")
save(e, 170, 29)
