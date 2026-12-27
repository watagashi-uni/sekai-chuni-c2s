"""Journey MASTER"""
from song import *
e = start()
# 7, 11 and 38: the opposite tap in between frees the same
# hand to lift twice, even at 234 ms spacing.
for m, x in ((7.375, 11), (11.375, 1)):
    e.air(m, x)
e.air(38.375, 8, 'AUR')

# 4 and 8: the raised hand returns after the opposite edge.
# 15: both lift before the alternating short holds.
e.long(16, 12).ex = True
for m, x, b, y in ((4.6875, 9, 5.0625, 8), (8.6875, 1, 9.0625, 4),
                   (15.75, 1, 16.0625, 4), (15.75, 12, 16, 12),
                   (28.625, 6, 28.9375, 8), (29.625, 6, 29.875, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)

# 32-34: the tap and the inward slide release together. Follow
# the staggered returns, then land both at the crossing slides.
for b, x in ((33.875, 8), (34.25, 1), (34.25, 12)):
    e.long(b, x).ex = True
for m, x, b, y, c, z, d in ((32.625, 1, 32.9375, 8, 7, 12, 32.875),
                           (33.625, 12, 33.875, 8, 5, 4, 33.8125),
                           (34, 1, 34.25, 1, 12, 12, 34.25)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
    e.line(m, c, d, z)

# 39-45: sustain the four broad ups through their rests. Keep
# the full-width refrain accents upright at 50 and 57.
for m, x, y in ((39.875, 1, 6), (40.875, 7, 7), (43.875, 8, 12), (44.875, 1, 5)):
    b = m + (.3125 if m == 39.875 else .25)
    if m in (40.875, 44.875):
        e.long(b, y).ex = True
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
e.line(50.75, 8, 51)
# 57.5: take the centre of the next chord. The right hand
# stays free for the outer hit beside it.
e.line(57.5, 8, 57.75, 5)

# 7 and 46: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7.875, 0, 4), (46.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 55 and 56: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((55.5, 0, 5), (56.5, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 67 and 68: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((67, 0, 4), (67.25, 8, 8), (68, 8, 8), (68.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 78: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(78.1875, 11, 78.375, 8)
# 78: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(78.6875, 0, 78.9375, 4)
save(e, 235, 29)
