"""ドレミファロンド MASTER"""
from song import *
e = start()
# m1.25: follow the guide on the floor from the non-flick head.
e.ground()

# m3.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(3.75, 0, 'CHR')
e.line(3.75, 0, 4, 0)
e.line(3.75, 11, 4, 11)
e.line(4.75, 0, 5, 0)
e.kind(4.75, 11, 'CHR')
e.line(4.75, 11, 5, 11)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5 + 11/12)
e.line(5.75, 11, 5 + 11/12, 11)
e.line(10.75, 0, 11, 4)
e.line(10.75, 11, 11, 9)
e.line(12.75, 0, 13)
e.line(12.75, 11, 13, 12)
e.line(14.75, 0, 14 + 11/12)
e.line(14.75, 5, 14 + 11/12)
save(e, 603, 27)
