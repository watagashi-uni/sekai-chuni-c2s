"""Snow Fairy Story MASTER"""
from song import *
e = start()

# m49-50: each expanding arm flicks away while the next
# hand starts at the other edge. Keep all three heads.

# m38.75: the guide ends on a flick. Lift from the strip.
e.long(38.75, 11, end=True).air = 'AUR'
e.long(46.75, 0, end=True).air = 'AUL'

# m49.375: Keep the source lifts on the original hits and releases.
e.air(49.375, 9, 'AUR')
e.air(50.375, 9, 'AUR')

# m11.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(11.375, 0, 11.625, 5)
e.kind(11.375, 9, 'CHR')
e.line(11.375, 9, 11.625)
e.line(12.25, 5, 12.5, 8)
e.kind(12.25, 11, 'CHR')
e.line(12.25, 11, 12.5)
e.line(38, 0, 38.25)
e.line(38, 8, 38.25)
save(e, 612, 27)
