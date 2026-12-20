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
for m in (50.75, 57.5):
    e.line(m, 8, m+.25)
save(e, 235, 29)
