"""自傷無色 MASTER"""
from song import *
e = start()

# m5.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(5.75, 5, 6, 0)
e.kind(5.75, 12, 'CHR')
e.line(5.75, 12, 6)
e.kind(9.75, 0, 'CHR')
e.line(9.75, 0, 10, 5)
e.line(9.75, 7, 10, 12)
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 1)
e.kind(17.5, 8, 'CHR')
e.line(17.5, 8, 17.75, 12)
save(e, 67, 26)
