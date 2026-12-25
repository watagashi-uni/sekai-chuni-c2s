"""ハナタバ MASTER"""
from song import *
e = start()

# m49: the three full-width strikes each cover the contraction
# to half width six ticks later. Keep three independent strikes.

# m17.5: carry the lifts across the gap to the next keys.
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 5)
e.kind(19.5, 8, 'CHR')
e.line(19.5, 8, 19.75, 11)
e.kind(21.5, 7, 'CHR')
e.line(21.5, 7, 21.75, 8)

# m25.875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(25.875, 5, 'CHR')
e.kind(57.875, 9, 'CHR')
save(e, 759, 28)
