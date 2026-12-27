"""ヤミナベ!!!! EXPERT"""
from song import *
from draft import guard
e = start()
# 16-17: alternate hands on the eight full-width accents. The two
# intervening taps belong to whichever hand has just landed.
for i in range(7): e.air(16 + i/4, 8)
# 45: the left hand answers the zigzag with all five left flicks,
# matching the five right flicks with the hands exchanged at 46.
for m, k in ((45.25, 6), (45 + 5/6, 1)): e.air(m, k, 'AUL')
# 49 and 62: carry the single up flick to the next double. At
# the later pause both hands lift and land on the two new keys.
e.kind(49.25, 6, 'CHR')
e.line(49.25, 6, 49.75, 5)
e.kind(62.375, 1, 'CHR')
e.line(62.375, 1, 62.875, 6)
e.line(62.375, 12, 62.875, 13)
# 85.25 and 102.25: the hands lift together twice. At 103 the
# left hand lifts on the beat, the right plays the intervening
# gold notes. Exchange roles at 104.25. At 110 alternate RLRLR.
e.air(85.25, 2, 'AUL')
e.long(85.25, 13, end=True).air = 'AUR'
e.air(102.25, 8, 'AUR')
for i in range(3):
    e.air(103.25 + i/4, 5, 'AUL')
    e.air(104.25 + i/4, 12, 'AUR')
for m, k, direction in ((110.25, 10, 'AUR'), (110 + 5/12, 2, 'AUL'), (110.5, 10, 'AUR')):
    e.air(m, k, direction)
# 35.625: the scroll slows, but there is still a 167 ms rest
# before the new full-width attack. Keep both original strips
# separate, including the pulsing edges after the gap.

# 28.0625 and 122.3125: keep the real attacks 75 and 50 ms after
# the two inward tips. Gold avoids an early hit from the moving hand.
e.kind(28.0625, 5, 'CHR')
e.kind(122.3125, 7, 'CHR')

# 2: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(2.875, 0, 3.25, 0)
# 26: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(26.25, 12, 26.5, 12)
# 50: carry the paired flicks over the gap to the two new heads.
e.line(50.25, 0, 50.625, 0)
e.line(50.25, 8, 50.625, 11)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 329, level=32)
