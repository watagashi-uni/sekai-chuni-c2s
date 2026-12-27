"""ツギハギスタッカート MASTER"""
from song import *
e = start()
# 27: the right hand flicks up as the left begins its long way to the
# edge. It stays up as long as the slide lasts and both end together.
e.kind(27.375, 9, 'CHR')
e.line(27.375, 9, 28, 13)

# 31, 35, 39 and 43: the line ends on one flick at each edge. The second
# hand stays up while the other plays the middle, then comes down on its
# next key.
for m, x, end, y in ((31.25, 0, 31.5, 7), (35.25, 13, 35.625, 11),
                     (39.25, 0, 39.5, 0), (43.25, 13, 43.5, 13)):
    e.kind(m, x, 'CHR')
    if m == 31.25:
        e.long(end, y).ex = True
    e.line(m, x, end, y)

# 54 and 58: a wave of ups across the field, two for each hand 216 ms
# apart with nothing between. Keep every lift.
for m, x in ((54.625, 0), (54.75, 9), (58.625, 13), (58.75, 4)):
    e.air(m, x)

# 6 and 7: hold both flicks through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((6.5, 0, None), (6.5, 13, 8), (7, 0, 0), (7, 13, None)):
    e.line(m, x, m+0.375, y)
save(e, 71, 28)
