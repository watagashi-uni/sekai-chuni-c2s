"""glow MASTER"""
from song import *
e = start()

# m13.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.75, 3, 'CHR')
e.line(13.75, 3, 13.875, 5)
e.kind(13.75, 11, 'CHR')
e.line(13.75, 11, 13.875)
e.kind(15.75, 0, 'CHR')
e.line(15.75, 0, 15.875)
e.kind(15.75, 7, 'CHR')
e.line(15.75, 7, 15.875)
e.kind(17.75, 3, 'CHR')
e.line(17.75, 3, 17.875)
e.kind(17.75, 11, 'CHR')
e.line(17.75, 11, 17.875, 8)

# m3.71875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(3.71875, 11, 'CHR')
save(e, 339, 26)
