"""深海少女 MASTER"""
from song import *
e = start()

# m61.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(61.5, 0, 61.75, 4)
e.line(61.5, 8, 61.75)
e.kind(74.75, 0, 'CHR')
e.line(74.75, 0, 75, 5)
e.kind(74.75, 12, 'CHR')
e.line(74.75, 12, 75, 8)
e.line(75.5, 0, 75.75)
e.line(75.5, 8, 75.75)
save(e, 258, 27)
