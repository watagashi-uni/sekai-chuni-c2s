"""街 MASTER"""
from song import *
e = start()

# m48.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(48.75, 0, 'CHR')
e.line(48.75, 0, 49, 0)
e.line(48.75, 7, 49)
save(e, 217, 27)
