"""トンデモワンダーズ MASTER"""
from song import *
e = start()
# m6, 61.625 and 69.625. Five flicks 87 ms apart. Each hand
# would repeat in 174 ms. Lift on the first and final pair of
# attacks (the first and fifth use the same hand).
e.air(6, 8)
e.air(6.1875, 8)
e.air(61.625, 8, 'AUR')
e.air(69.625, 1, 'AUL')

# m12-16. Keep the paired lifts at the short hold tails. The wide
# single flick just before each double has no spare hand to lift.

# m25 and 33. Only one hand is free above the long slide. It can
# lift on the first and third expanding taps, 0.349 s apart.
e.air(25, 14, 'AUR')
e.air(33, 1, 'AUL')

# m66.375. Match the first pair of inward flicks on both tails.
# Wait through the first centre hit, then alternate the two lifts
# before the short full hold. Keep all three widening attacks.
e.long(66.25, 10).air = 'AUL'
e.air(66.625, 6)

# m83-85. Keep the rapid alternating slides into the centre
# separate. Their heads are still at opposite edges.

# 0 and 80: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((0.875, 0, 5), (80.875, 8, 8)):
    e.line(m, x, m+0.25, y)
# 9: carry the right slide release straight up to the next tap.
e.line(9.75, 12, 10, 11)
# 10 and 11: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((10.625, 0, 4), (11, 12, 12), (11.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 17: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(17.25, 5, 17.5, 0)
# 37: hold both slide releases up to the next chord.
e.line(37.75, 0, 38, 0)
e.line(37.75, 12, 38, 12)
# 75 and 77: hold both lifts up to the next chord.
for m, x, y in ((75.75, 0, 0), (75.75, 12, 11), (77.75, 0, 0), (77.75, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 127, 32)
