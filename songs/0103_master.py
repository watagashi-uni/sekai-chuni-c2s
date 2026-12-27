"""ニジイロストーリーズ MASTER"""
from song import *
e = start()
# 40: the staggered slides release together. Both hands
# wait above the same outside keys until the chord returns.
for x in (1, 13):
    e.line(40.25, x, 40.75, x)

# 1: carry the left flick inwards to the next tap.
e.line(1.25, 0, 1.5, 4)
# 2: open out from the paired flicks to the next chord.
e.line(2+2/3, 4, 3, 0)
e.line(2+2/3, 8, 3, 12)
# 48: keep both hands up from the flicks to the next pair of hits.
e.line(48.25, 4, 48.5, 0)
e.line(48.25, 12, 48.5, 11)
# 66: hold both slide releases up to the next chord.
e.line(66, 0, 66.25, 0)
e.line(66, 12, 66.25, 12)
# 82: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(82.5, 0, 82+2/3)
e.line(82.5, 8, 82+2/3, 9)
save(e, 103, 29)
