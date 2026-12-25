"""インタビュア MASTER"""
from song import *
e = start()

# m21.875: Keep the source lifts on the original hits and releases.
e.air(21.875, 5, 'AUR')

# m23.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(23.5, 0, 23.75, 4)
e.line(23.5, 12, 23.75, 9)
e.line(29.5, 0, 29.75, 5)
e.line(29.5, 7, 29.75, 12)
e.line(33.5, 0, 33.75, 5)
e.line(33.5, 7, 33.75, 12)
e.line(71.5, 5, 71.75, 0)
e.line(71.5, 11, 71.75)
save(e, 330, 26)
