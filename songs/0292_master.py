"""いちにのさんで MASTER"""
from song import *
e = start()

# m16.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(16.625, 0, 'CHR')
e.line(16.625, 0, 16.75, 5)
e.line(20, 0, 20.125)
e.line(22, 0, 22.125)
e.kind(22, 12, 'CHR')
e.line(22, 12, 22.125, 7)
save(e, 292, 26)
