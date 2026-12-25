"""悪ノ召使 MASTER"""
from song import *
e = start()

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 17, 5)
e.line(16.75, 7, 17, 12)
e.line(18.75, 0, 19, 0)
e.line(18.75, 12, 19, 7)
e.line(20.75, 0, 21, 0)
e.line(20.75, 12, 21)
save(e, 191, 27)
