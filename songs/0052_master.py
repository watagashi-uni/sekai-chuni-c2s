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

# 6: carry the right flick straight up to the next tap.
e.line(6+17/24, 12, 6.875, 12)
# 16: carry the left flick inwards to the next tap.
e.line(16+11/24, 0, 16.75, 4)
# 20: alternate the flicks, starting on the right. Leave the ground
# notes to the opposite hand.
for m, x, y in ((20.125, 12, 8), (20.375, 0, 0), (20.625, 8, 12)):
    e.line(m, x, m+5/24, y)
# 26: keep both hands up from the slide releases to the next pair of
# hits.
e.line(26.5, 1, 26.75, 0)
e.line(26.5, 12, 26.75, 12)
save(e, 52, 29)
