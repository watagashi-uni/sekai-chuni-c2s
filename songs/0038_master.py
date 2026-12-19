"""ブリキノダンス MASTER"""
from song import *

e = start()
# m56.625: the centre swipe switches from the left hand to
# the right on the next chord. Give both their original lifts.
e.air(56.625, 7, 'AUL')
# m24.625 and 60.625 repeat with the same hand(s) in 174 ms.
# Keep the later lift only, including the pair outside the ring.
save(e, 38, 30)
