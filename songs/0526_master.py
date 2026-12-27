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

# 19: carry the right flick straight up to the next tap.
e.line(19.75, 11, 19.875, 12)
# 20: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(20.9375, 11, 21.0625, 11)
# 30, 31 and 32: alternate the slide releases over the rests, starting
# on the right.
for m, x in ((30.25, 12), (31.25, 0), (32.25, 12)):
    e.line(m, x, m+0.125, x)
# 33: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(33.25, 0, 33.375, 4)
save(e, 526, 26)
