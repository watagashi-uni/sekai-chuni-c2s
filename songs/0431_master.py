"""flos MASTER"""
from song import *
e = start()
# m8.25: follow the guide on the floor from the non-flick head.
e.ground()

# m32: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(32, 0, 'CHR')
e.line(32, 0, 32.25)
e.kind(32, 11, 'CHR')
e.line(32, 11, 32.25, 8)
save(e, 431, 27)
