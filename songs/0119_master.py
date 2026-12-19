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
save(e, 119, 30)
