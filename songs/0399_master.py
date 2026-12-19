"""Disco No.39 MASTER"""
from song import *

e = start()
# m2 and 6: the gold up is opposite a long wave. Keep the
# idle hand up for the two beats before the wave swings back.
for m, key in ((2, 13), (6, 2)):
    e.line(m, key, m + .5)
# m5.5/9.5: the slide fans out. Start on its original side
# and alternate the next two ups. Leave the last narrow hit
# down, 207 ms before the following chord.
e.long(9.5, 4, end=True).air = 'AIR'
for m in (5, 9):
    for part in (.625, .75):
        e.air(m + part, 6 if m == 5 else 10)
# m17.9375: the wide right flick precedes a full-width
# left flick. Each hand has its own accent.
e.air(17.9375, 12, 'AUR')
# m25: the outer taps switch sides each time. The centre
# ups alternate R-L-R-L, just as the wider ones that follow.
for i in range(4):
    e.air(25 + i/8, 7)
save(e, 399, 30)
