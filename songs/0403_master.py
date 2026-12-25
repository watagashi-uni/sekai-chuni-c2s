"""番凩 MASTER"""
from song import *
e = start()
# m2.625: follow the guide on the floor from the non-flick head.
e.ground()

# m22.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.75, 0, 22.875)
e.line(22.75, 12, 22.875, 8)
e.line(50.25, 5, 50.5, 0)
e.line(50.25, 8, 50.5, 12)
save(e, 403, 27)
