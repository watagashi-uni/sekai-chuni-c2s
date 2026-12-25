"""メリュー MASTER"""
from song import *
e = start()

# m25.75: Keep the repeated lifts on the outer lane. The other
# hand takes the moving keys of each chord.
e.air(25.75, 12, 'AIR')
e.air(29.75, 0, 'AIR')
e.air(62.75, 11, 'AIR')
e.air(63.625, 11, 'AIR')
e.air(63.75, 11, 'AIR')
e.air(64.75, 11, 'AIR')
e.air(65.875, 11, 'AIR')
e.air(66.75, 0, 'AIR')
e.air(67.625, 0, 'AIR')
e.air(67.75, 0, 'AIR')
e.air(68.625, 0, 'AIR')
e.air(68.75, 0, 'AIR')
e.air(69.625, 0, 'AIR')
e.air(69.75, 0, 'AIR')
e.air(70.25, 5, 'AIR')
e.air(71.625, 0, 'AIR')
e.air(72.25, 0, 'AIR')
e.air(72.25, 8, 'AIR')

# m17: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(17, 11, 'CHR')
e.line(17, 11, 17.25, 11)
e.kind(17.375, 11, 'CHR')
e.line(17.375, 11, 17.625)
e.kind(19, 0, 'CHR')
e.line(19, 0, 19.25, 0)
e.kind(19.375, 0, 'CHR')
e.line(19.375, 0, 19.625)
e.line(62, 0, 62.25, 5)
e.line(66, 12, 66.25, 7)
save(e, 218, 26)
