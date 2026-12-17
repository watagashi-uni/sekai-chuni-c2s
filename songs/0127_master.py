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
save(e, 127, 32)
