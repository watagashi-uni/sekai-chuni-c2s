"""potatoになっていく MASTER"""
from song import *
e = start()
# 3 and 17: the isolated up leads back into the next pickup.
# Follow the diagonal through the empty third of the bar.
for m, x, y in ((3.5, 7, 1), (17.5, 1, 6)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+1/3, y)

# 20-23, 33 and 35-36: shield the strikes on the previous tips.
# The other hand is still taking the intervening note.
for m, x in ((20.125, 12), (21.125, 7), (21.375, 5), (21.625, 12), (22.5, 4),
             (23.5, 4), (33, 5), (33.5, 7), (35.125, 0), (35.375, 8), (36.125, 12), (36.375, 4)):
    e.kind(m, x, 'CHR')

# 22-23: both middle accents lift over a rest. The following
# centre hit (or right half of the chord) is the landing.
for m, b in ((22.625, 22+5/6), (23.625, 23.875)):
    e.kind(m, 7, 'CHR')
    e.line(m, 7, b, 8)
save(e, 52, 29)
