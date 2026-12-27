"""ロストワンの号哭 MASTER"""
from song import *
e = start()
# 1.75 and 25.5: keep the quick oscillations, together first and
# then a hand at a time. At 33.375 the pair just 185 ms later needs
# both hands for its lift, so leave the centre release on the ground.
# 43 and 47: the right hand finishes the outside curve. The left
# takes the central arrow 185 ms later, just as in the mirror at 45.
# The two lifts by either one hand are at least 463 ms apart.
for m in (43.375, 47.375):
    e.long(m, 13, end=True).air = 'AUR'

# 33 and 51-55: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((33, 0, 4), (51, 12, 12), (53, 0, 0), (55, 12, 12)):
    e.line(m, x, m+0.1875, y)
# 67: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(67.5, 0, 8, 67.75, 0)
save(e, 98, 33)
