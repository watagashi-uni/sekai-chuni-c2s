"""リレイアウター MASTER"""
from song import *

e = start()
# m14 and 42: keep the marks on the opening strips.
# m63-64.625: the short alternating strips shake while the
# tempo falls from 151 to 23. Preserve each head and jump.
# m77.9375: the duplicated guides draw one heart on the
# double hold. Trace its outline once, leaving the middle open.
half = [(0, 0), (1.5, 2), (3.67, 6), (5.33, 12), (6.33, 18),
        (6.67, 24), (6.5, 29), (6.1, 33), (5.6, 36), (4.9, 38),
        (4.2, 39), (3.33, 40), (2.46, 39), (1.76, 38), (1.06, 36),
        (.56, 33), (.16, 29), (0, 24)]
for side in (-1, 1):
    e.draw(*((77.9375 + t/384, 8 + side*x) for x, t in half), color='BLK')
# m78.89: the two short marks inside the next broad strip.
for x in (7+1/3, 14):
    write(e, 78 + 347/384, 1/384, [arc(0, 0, 1.15, 3.5, 0, 2, 12)], x)

# m81-83: stay on the middle strip with one finger. The
# other hand travels the outside curves and takes the ups.
# m92.75: the same heart flashes in three ticks at 16x.
# Draw one path per side without starting a playable slide.
for side in (-1, 1):
    for path in (((0, 0), (5.33, 1), (6.67, 2), (3.33, 3)),
                 ((0, 2), (3.33, 3))):
        e.draw(*((92.75 + t/384, 8 + side*x) for x, t in path), color='YEL')
for piece in e.c.crushes:
    if piece.tick >= e.t(92.75):
        piece.shape = 'DEF'
save(e, 435, 30)
