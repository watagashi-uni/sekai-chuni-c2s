"""タイムマシン MASTER"""
from song import *
e = start()

# m4.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(4.375, 4, 4.75, 7)
e.line(4.375, 12, 4.75)
e.line(32, 1, 32.25, 5)
e.line(32, 9, 32.25)
e.kind(42.625, 0, 'CHR')
e.line(42.625, 0, 43, 0)
e.kind(42.625, 13, 'CHR')
e.line(42.625, 13, 43, 8)
save(e, 8, 27)
