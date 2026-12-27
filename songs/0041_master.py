"""スイートマジック MASTER"""
from song import *
e = start()

# m18.75: The six chords change direction together at m36.
# At m60 the hands alternate lifts on the centre and right.
e.air(18.75, 7, 'AUR')
e.air(18.875, 9, 'AUR')
e.air(19.75, 5, 'AUL')
e.air(19.875, 3, 'AUL')
e.air(36.25, 4, 'AUR')
e.air(36.25, 12, 'AUR')
e.air(36.375, 0, 'AUL')
e.air(36.375, 8, 'AUL')
e.air(36.5, 3, 'AUR')
e.air(36.5, 11, 'AUR')
e.air(36.625, 0, 'AUL')
e.air(36.625, 8, 'AUL')
e.air(36.75, 1, 'AUR')
e.air(36.75, 9, 'AUR')
e.air(60, 5, 'AUL')
e.air(60.125, 11, 'AUR')
e.air(60.25, 5, 'AUL')
e.air(63.25, 12, 'AIR')
e.air(63.75, 5, 'AIR')
e.air(64.25, 12, 'AIR')
e.air(65.25, 0, 'AIR')
e.air(65.75, 7, 'AIR')
e.air(66.25, 0, 'AIR')
e.air(69.75, 5, 'AUR')
e.air(71.75, 11, 'AUR')

# m2.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(2.75, 5, 'CHR')
e.line(2.75, 5, 3, 0)
e.kind(2.75, 12, 'CHR')
e.line(2.75, 12, 3, 7)
e.kind(4.75, 0, 'CHR')
e.line(4.75, 0, 5, 0)
e.kind(4.75, 7, 'CHR')
e.line(4.75, 7, 5)
e.line(21, 0, 21.25)
e.line(21, 12, 21.25, 12)
e.line(38.75, 0, 39, 0)
e.line(38.75, 8, 39, 5)

# 14: carry the left flick inwards to the next tap.
e.line(14.9375, 0, 15.125, 4)
# 25: carry the right flick straight up to the next tap.
e.line(25, 11, 25.25, 12)
# 35: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(35.25, 8, 35.4375, 12)
# 52: carry both flicks to the right in parallel across the rest.
e.line(52.5, 1, 53, 5)
e.line(52.5, 9, 53, 12)
save(e, 41, 27)
