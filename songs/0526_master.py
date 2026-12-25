"""彗星ノ銀河 MASTER"""
from song import *
e = start()
# m26.125: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(17.25, 0, 17.375, 0)
e.line(17.25, 7, 17.375)
e.line(26, 0, 26.125)
save(e, 526, 26)
