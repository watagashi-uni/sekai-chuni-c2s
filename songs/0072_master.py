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

# 22: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(22.75, 10, 23, 12)
# 27: bring both hands in from the outer flicks to the narrower chord.
e.line(27, 0, 27.25, 5)
e.line(27, 11, 27.25, 8)
# 39: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(39.75, 4, 40, 5)
e.line(39.75, 12, 40)
# 40: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(40.25, 0, 40.5625, 4)
# 40: carry the right flick outwards to the next slide.
e.line(40.75, 8, 41, 12)
# 45-51: alternate the flicks over the rests, starting on the left.
for m, x, y in ((45.6875, 0, 4), (47.6875, 12, 8), (49.6875, 4, 0), (51.6875, 8, 12)):
    e.line(m, x, m+0.1875, y)
save(e, 72, 29)
