"""ピッコーン！！ MASTER"""
from song import *
e = start()
# m25.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17: stay on the left through the trace head as the right lifts.
e.carry(17.75, 0, (17.75 + 4/384, 0, 7))

# m37: the up traces contract to the left while the right
# hand returns to tap. No plates in front of the staircase.
e.clear(37.5, 37.76, kinds=('FLK',))
e.line(37.5, 13, 37.75, via=((37.625, 0, 11, 5),))
e.c.lines[-1].points[-1] = (e.t(37.75), 0, 5, 5, True)
# m53: start the outward swipe beside the hold.
e.place(53.26, 9, 11, 2)

# m32.25: the guide ends on a flick. Lift from the strip.
e.long(32.25, 13, end=True).air = 'AUR'
e.long(33.5, 11, end=True).air = 'AUR'

# m13.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(13.75, 0, 14, 0)
e.line(13.75, 7, 14, 8)
e.line(21.5, 1, 21.75, 0)
e.line(21.5, 9, 21.75)

# m31.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(31.625, 9).ex = True
e.long(32.625, 0).ex = True
e.kind(41.625, 5, 'CHR')
save(e, 790, 28)
