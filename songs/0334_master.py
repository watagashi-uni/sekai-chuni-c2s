"""Vampire's ∞ pathoS MASTER"""
from song import *
e = start()
# m10, 26, 41 and 60. A 24th pickup repeats on one key
# of a chord after 75 ms. Use the two halves for two fingers.
for m, step, x, w in ((10, 17, 7, 2), (26, 11, 7, 2),
                      (41, 5, 0, 2), (41, 17, 12, 2), (60, 23, 0, 4)):
    for i in (0, 1):
        e.place(m+(step+i)/24, x, x+w*(i if x else 1-i), w)

# m15-16 and 39-40. The repeated taps beside each arc are
# just two keys wide. Offset them one key each way, outside
# first, so the free hand can roll towards the next hit.
for m, right in ((15, True), (15.5, False), (16, True),
                 (39, False), (39.5, True), (40, False)):
    for i in (0, 1):
        x = 12-2*i if right else 2+2*i
        e.place(m+(5+i)/24, 11 if right else 3, x, 2)

# m28. Split the full-width repeat into right then left.
# Lift left on the first gold, keep the reply down and lift
# both on the pair 448 ms after the first gold.
e.place(28+11/24, 10, 8, 8)
e.place(28.5, 4, 0, 8)
e.air(28.5, 4, 'AUL')

# m31.125. Both sides of the little braid are played. Keep
# the two separate paths all the way through the crossings.
save(e, 334, 31)
