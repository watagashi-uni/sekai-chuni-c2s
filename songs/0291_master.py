"""フェレス MASTER"""
from song import *

e = start()
# m56 and 90: seven broad flicks walk across the middle
# and back. Follow the alternating directions, one hand each
# way. Each hand has 364 ms before its next lift.
for m, pattern in ((56, 'RLRLRLR'), (90, 'LRLRLRL')):
    for i, side in enumerate(pattern):
        e.air(m + i/6, 8 if side == 'R' else 7, 'AU' + side)
save(e, 291, 30)
