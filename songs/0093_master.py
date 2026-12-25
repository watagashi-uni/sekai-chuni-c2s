"""青く駆けろ！ MASTER"""
from song import *
e = start()

# m44: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(44, 0, 44.25, 4)
e.kind(45, 0, 'CHR')
e.line(45, 0, 45.25, 4)
e.kind(46, 0, 'CHR')
e.line(46, 0, 46.25)
e.kind(47, 0, 'CHR')
e.line(47, 0, 47.25)
save(e, 93, 27)
