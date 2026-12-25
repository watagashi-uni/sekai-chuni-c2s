"""砂の惑星 MASTER"""
from song import *
e = start()

# m20.5: One hand lifts every 237 ms through each triplet.
# The other hand strikes the keys between the accents.
e.air(20.5, 8, 'AIR')
e.air(20.59375, 7, 'AIR')
e.air(22.5, 3, 'AIR')
e.air(22.59375, 1, 'AIR')
e.air(24.5, 3, 'AUL')
e.air(24.59375, 1, 'AUL')
e.air(25.5, 11, 'AUR')
e.air(25.59375, 5, 'AUR')
e.air(38.5, 3, 'AIR')
e.air(38.59375, 1, 'AIR')
e.air(39.5, 5, 'AUR')
e.air(40.5, 8, 'AIR')
e.air(40.59375, 7, 'AIR')
e.air(42.5, 3, 'AUL')
e.air(42.59375, 1, 'AUL')
e.air(43.5, 5, 'AUL')
e.air(39.59375, 5, 'AUL')
e.air(43.59375, 5, 'AUR')

# m11.3125: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(11.3125, 4, 'CHR')
e.line(11.3125, 4, 11.4375, 5)
e.kind(11.3125, 8, 'CHR')
e.line(11.3125, 8, 11.4375, 8)
e.kind(15.3125, 4, 'CHR')
e.line(15.3125, 4, 15.4375, 5)
e.kind(15.3125, 8, 'CHR')
e.line(15.3125, 8, 15.4375, 8)
e.line(20, 0, 20.125, 5)
e.line(20, 8, 20.125)
save(e, 219, 27)
