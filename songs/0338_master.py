"""Where shall we go? MASTER"""
from song import *
e = start()

# m13.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.25, 0, 'CHR')
e.line(13.25, 0, 13.5, 0)
e.line(13.25, 5, 13.5)
e.line(14.25, 5, 14.5)
e.kind(14.25, 12, 'CHR')
e.line(14.25, 12, 14.5, 7)
save(e, 338, 26)
