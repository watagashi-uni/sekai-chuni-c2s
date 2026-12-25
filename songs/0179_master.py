"""炉心融解 MASTER"""
from song import *
e = start()

# m39.625: Keep the source lifts on the original hits and releases.
e.air(39.625, 11, 'AUR')
e.air(39.75, 5, 'AUL')

# m22: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22, 0, 22.25)
e.line(22, 7, 22.25, 5)
e.kind(22.5, 5, 'CHR')
e.line(22.5, 5, 22.75, 5)
e.kind(22.5, 12, 'CHR')
e.line(22.5, 12, 22.75)
e.kind(24, 5, 'CHR')
e.line(24, 5, 24.25, 5)
e.kind(24, 12, 'CHR')
e.line(24, 12, 24.25)
e.kind(24.5, 0, 'CHR')
e.line(24.5, 0, 24.75, 5)
e.kind(24.5, 7, 'CHR')
e.line(24.5, 7, 24.75, 12)
e.line(26, 5, 26.25, 0)
e.line(26, 12, 26.25, 7)
e.line(26.5, 0, 26.75, 5)
e.line(26.5, 7, 26.75, 12)

# m7.3125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(7.3125, 12, 'CHR')
e.kind(13.3125, 5, 'CHR')
e.kind(27.5625, 5, 'CHR')
e.kind(35.3125, 12, 'CHR')
save(e, 179, 27)
