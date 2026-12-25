"""「１」 MASTER"""
from song import *
e = start()

# m43.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(43.5, 5, 'CHR')
e.line(43.5, 5, 43.75, 4)
e.kind(43.5, 12, 'CHR')
e.line(43.5, 12, 43.75)
save(e, 132, 27)
