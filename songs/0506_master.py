"""QUEEN MASTER"""
from song import *
e = start()
# 12, 16 and their reprises: each guide is one straight
# stroke out and back. Use constant widths and a visible
# corner at the exact reversal, including the wider coda.
for m, a, b, w in ((12, 0, 5, 4), (16, 12, 7, 4), (52, 0, 5, 4),
                    (56, 12, 7, 4), (94, 0, 5, 5), (98, 11, 5, 5)):
    e.drop(m+.25, a)
    e.slide((m+.25, a, w), (m+.375, b, w), (m+.5, a, w))

# 16: keep the middle hand up through the two-bar rest.
e.line(16.5, 4, 18.5, 0)

# 32: lift both hands from the crossing and again on the
# accented pair, staying up through the second gap.
for x in (1, 9):
    e.long(32, x, end=True).air = 'AIR'
e.long(32.5, 0).ex = True
e.line(32.125, 0, 32.5, 0)
e.line(32.125, 8, 32.5, 5)

# 47 and 89: the right hand repeats its up while the left
# plays the gold steps. Hold the following left up at 48.
for m in (47.625, 89.625):
    e.air(m, 11)
e.line(48, 0, 48.5, 0)
save(e, 506, 29)
