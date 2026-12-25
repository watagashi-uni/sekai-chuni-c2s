"""相生 MASTER"""
from song import *
e = start()

# m22.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.625, 0, 23, 4)
e.kind(22.625, 7, 'CHR')
e.line(22.625, 7, 23, 8)
e.line(31.75, 0, 32, 0)
e.line(31.75, 11, 32, 7)
e.line(49, 7, 49.25)
e.line(49, 12, 49.25)
save(e, 351, 26)
