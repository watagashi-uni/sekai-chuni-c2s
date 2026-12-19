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
save(e, 107, 30)
