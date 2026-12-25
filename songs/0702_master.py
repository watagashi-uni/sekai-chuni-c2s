"""ラムネ MASTER"""
from song import *
e = start()
# m65.5: follow the guide on the floor from the non-flick head.
e.ground()

# m21.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(21.25, 3, 'CHR')
e.line(21.25, 3, 21.75, 0)
e.kind(21.25, 11, 'CHR')
e.line(21.25, 11, 21.75, 13)
e.line(24.25, 5, 24.75)
e.line(24.25, 8, 24.75, 8)
e.line(25.25, 5, 25.75, 5)
e.line(25.25, 8, 25.75, 8)
save(e, 702, 28)
