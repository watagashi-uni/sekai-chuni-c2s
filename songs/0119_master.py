"""ワールズエンド・ダンスホール MASTER"""
from song import *

e = start()
# m33-34: two centre ups in succession. The outside taps
# switch sides, so the two ups also switch hands.
for m in (33.25, 34.25):
    e.air(m, 7, 'AIR')
# m52 and 60: five swipes fan across the floor. Keep the
# fourth in each mirror: the fifth belongs to the other hand.
e.air(52.375, 12, 'AUR')
e.air(60.375, 2, 'AUL')
# m31, 33 and 50: keep only the latter of two same-hand lifts.
# m63-64.5: retain the accelerating pair of loops.

# 20, 24 and 50: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((20.75, 0, 0), (20.75, 12, 12), (24.75, 0, 0), (24.75, 12, 12), (50.5, 0, 1),
                (50.5, 8, 9)):
    e.line(m, x, m+0.25, y)
# 28, 30 and 32: carry the right flicks across the gaps to the next
# taps.
for m, x, y in ((28.375, 12, 13), (30.375, 8, 13), (32.375, 12, 13)):
    e.line(m, x, m+0.25, y)
# 52 and 60: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((52.5, 5, 8), (60.5, 3, 8)):
    e.line(m, x, m+0.25, y)
save(e, 119, 30)
