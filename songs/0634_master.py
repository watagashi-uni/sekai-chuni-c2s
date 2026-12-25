"""光線歌 MASTER"""
from song import *
e = start()
e.flow()

# m36: Each pair flicks twice on the same side before switching.
e.air(36, 11, 'AUR')
e.air(36.5, 0, 'AUL')
e.air(37, 8, 'AUR')
e.air(37.5, 3, 'AUL')
e.air(38, 5, 'AUR')
e.air(38.5, 5, 'AUL')
e.air(40, 5, 'AUR')
e.air(40.5, 5, 'AUL')
e.air(41, 5, 'AUR')
e.air(42, 5, 'AUR')

# m1: carry the lifts across the gap to the next keys.
e.line(1, 12, 1.5, 8)
e.line(1.5, 0, 2, 0)
e.line(2, 11, 2.5, 12)
e.kind(19.375, 3, 'CHR')
e.line(19.375, 3, 19.625, 3)
e.line(19.375, 9, 19.625, 12)

# m17.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(17.625, 4, 'CHR')
save(e, 634, 28)
