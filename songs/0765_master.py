"""レム MASTER"""
from song import *
e = start()
e.flow()

# m24: the two fast outward exits follow the short guides.
# Leave the final four ticks to the release on each side.
for m, x, direction in ((24, 10, 'AUR'), (24.25, 5, 'AUL')):
    e.cut(m, x)
    e.long(m - 4/384, x, end=True).air = direction

# m9.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(9.75, 0, 'CHR')
e.line(9.75, 0, 9.875)
e.kind(9.75, 8, 'CHR')
e.line(9.75, 8, 9.875, 7)
e.line(10.75, 0, 10.9375)
e.line(10.75, 7, 10.9375, 7)
e.line(14.75, 0, 15, 0)
e.line(14.75, 7, 15, 7)
save(e, 765, 26)
