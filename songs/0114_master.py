"""裏表ラバーズ MASTER"""
from song import *

e = start()
# m30.5: left, right, then an up in the middle. The left hand
# takes the centre 377 ms after the first flick. Restore the right.
e.air(30.625, 12, 'AUR')
# m16, 49, 58: the outgoing hand lifts as the other starts.
# Keep each pair of strokes and the taps between them.
save(e, 114, 30)
