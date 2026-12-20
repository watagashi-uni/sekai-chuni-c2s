"""ブレス・ユア・ブレス MASTER"""
from song import *
e = start()
# 6/10: two left swipes alongside a right arc. 46/50: the
# left taps between the two right swipes. 52: keep all three
# widening outward pairs, starting on the narrowest one.
for m, x, air in ((6.625, 1, 'AUL'), (10.625, 1, 'AUL'),
                  (46.625, 9, 'AUR'), (50.625, 9, 'AUR'),
                  (52.375, 4, 'AUL'), (52.375, 9, 'AUR')):
    e.air(m, x, air)
# 8: the fast alternating run begins next to the moving tip.
e.kind(8+13/24, 9, 'CHR')
save(e, 72, 29)
