"""ray MASTER"""
from song import *
e = start()

# m15.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(15.375, 0, 15.75)
e.line(15.375, 12, 15.75, 12)
e.kind(19.375, 0, 'CHR')
e.line(19.375, 0, 19.625, 4)
e.kind(19.375, 12, 'CHR')
e.line(19.375, 12, 19.625, 9)
e.line(23.375, 0, 23.75, 0)
e.line(23.375, 12, 23.75)
e.kind(27.375, 0, 'CHR')
e.line(27.375, 0, 27.75, 0)
e.kind(27.375, 12, 'CHR')
e.line(27.375, 12, 27.75, 11)
save(e, 148, 26)
