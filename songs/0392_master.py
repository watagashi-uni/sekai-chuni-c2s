"""春嵐 MASTER"""
from song import *

e = start()
# m12/16 and 38/42: each three-flick figure stays on one
# hand while the other answers. Lift on the first and last,
# 429 ms apart, and play the middle hit on the ground.
for m, x, way in ((12, 2, 'AUL'), (16, 13, 'AUR'),
                  (38, 10, 'AUR'), (42, 5, 'AUL')):
    e.air(m + 9/16, x, way)

# m24/50/70: the double up needs both hands on the downbeat.
# Take the first and third of the four sweeps. At m28/54/74
# the next lift comes on a later slide release, so take two
# and four. Keep every ground accent and its mirrored answer.
for m, way, first, keys in (
        (24, 'AUL', 0, (2, 5, 8, 10)), (28, 'AUR', 1, (13, 10, 8, 10)),
        (50, 'AUR', 0, (13, 10, 8, 5)), (54, 'AUL', 1, (2, 5, 8, 5)),
        (70, 'AUR', 0, (12, 9, 6, 4)), (74, 'AUL', 1, (4, 7, 9, 7))):
    for i, x in enumerate(keys):
        e.air(m + .5 + i/8, x, way if i % 2 == first else '')

# m61-66: hold the far right throughout. The other hand
# climbs over the opening strip, then repeats the growing gold
# notes on the left. Keep both the full strip and the overlaps.
save(e, 392, 30)
