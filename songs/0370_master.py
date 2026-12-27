"""人生 MASTER"""
from song import *
e = start()
# 20.625-21: a key that narrows from the right, 1/16 apart: the lane edges as keys keep it at 5 (draft).
# 62-66: a wide hold over the middle (4-12) with critical keys at both edges and keys on the hold
# between them. Nothing goes: each hand covers its half, its inner fingers on its half of the hold
# and its outer ones on the edge; a key on the hold is struck again by one hand while the other
# keeps it down. check.py counts the hold as a third hand because it lies across the middle.
# 83-84.5, 85-85.75: a slide at the edge whose inner side flaps out to 12 keys and back every 1/8: an
# effect, kept as PJSK draws it.

# 1: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(1, 0, 1.25, 0)
e.line(1, 12, 1.25)
# 3: hold both flicks through the rest. Only the side with a new hit
# needs to land.
for m, x, y in ((3, 0, 0), (3, 12, None), (3.5, 0, 0), (3.5, 11, None)):
    e.line(m, x, m+0.25, y)
save(e, 370, 37)
