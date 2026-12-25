"""ぽかぽかの星 MASTER"""
from song import *
e = start()
# m30.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(25, 4, 'CHR')
e.line(25, 4, 25.5, 0)
e.kind(25, 9, 'CHR')
e.line(25, 9, 25.5, 12)
e.kind(73.5, 5, 'CHR')
e.line(73.5, 5, 74)
e.line(73.5, 11, 74, 8)
save(e, 617, 27)
