"""from Y to Y MASTER"""
from song import *
e = start()

# m4.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.625, 0, 'CHR')
e.line(4.625, 0, 4.875, 0)
e.line(4.625, 5, 4.875, 8)
e.line(5.625, 7, 5.875, 4)
e.kind(5.625, 12, 'CHR')
e.line(5.625, 12, 5.875)
save(e, 96, 27)
