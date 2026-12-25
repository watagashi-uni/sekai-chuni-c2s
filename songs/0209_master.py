"""メタモリボン MASTER"""
from song import *
e = start()

# m5.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(5.5, 0, 5.75, 3)
e.line(5.5, 13, 5.75, 11)
e.line(11.75, 0, 12, 0)
e.kind(11.75, 12, 'CHR')
e.line(11.75, 12, 12, 13)
e.line(13.5, 0, 13.75, 3)
e.line(13.5, 8, 13.75, 11)
e.line(19, 0, 19.25)
e.line(19, 12, 19.25)
save(e, 209, 26)
