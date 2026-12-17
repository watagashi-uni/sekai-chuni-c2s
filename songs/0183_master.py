"""フィクサー MASTER"""
from song import *
e = start()
# m0 and 1. One hand takes the outside accents and the other
# has two ups 222 ms apart. Keep the second lift. At m6.75
# the outside taps swap sides, freeing first left then right.
e.air(6.75, 7)

# m0-7, 19, 23, 35 and 58-61. The quick repeats are two
# 24ths on the same four keys. Give each finger half the hit,
# leaving the slides and simultaneous outer accents alone.
for m, step, x in ((0, 23, 5), (1, 23, 7), (2, 23, 5), (6, 23, 12),
                   (19, 20, 12), (23, 20, 0), (35, 11, 8), (35, 23, 7),
                   (58, 2, 7), (58, 8, 5), (58, 14, 7), (59, 8, 8),
                   (60, 2, 5), (60, 8, 7), (60, 14, 5), (61, 8, 4)):
    for i in (0, 1):
        offset = i if x >= 7 else 1-i
        e.place(m+(step+i)/24, x, x+2*offset, 2)

# m36.875. Both moving zigzags finish on an up at 37.625.
# Keep every jump and both lifts. At m62 the gold answers
# widen towards the edges, unlike the pairs in m58.
save(e, 183, 31)
