"""人生 MASTER"""
from song import *
e = start()
# 20.625-21: a key that narrows from the right, 1/16 apart, while the left hand strikes 0-4 and the
# right one holds the slide that runs out to the edge. PJSK's all start at lane 5.3 and lose 1.33
# lanes a step; the draft's rounding lets them wander between 5 and 6. All from 5, the right edge
# rounded as PJSK's (16 15 13 12 11 9 8).
for m, w in ((20.625, 11), (20.6875, 10), (20.75, 8), (20.8125, 7), (20.875, 6), (20.9375, 4), (21, 3)): e.place(m, 6, 5, w)
# 62-66: a wide hold over the middle (4-12) with critical keys at both edges and keys on the hold
# between them. Nothing goes: each hand covers its half, its inner fingers on its half of the hold
# and its outer ones on the edge; a key on the hold is struck again by one hand while the other
# keeps it down. check.py counts the hold as a third hand because it lies across the middle.
# 83-84.5, 85-85.75: a slide at the edge whose inner side flaps out to 12 keys and back every 1/8,
# over the zigzag of keys the other hand plays: an effect. A HOLD on the edge (0-4, 12-16), as it
# starts and ends.
for m, key, cell, m2 in ((83, 1, 0, 84.5), (85, 14, 12, 85.75)):
    e.drop(m, key); e.hold(m, m2, cell, 4)
save(e, 370, 37)
