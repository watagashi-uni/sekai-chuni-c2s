"""ミューテーション MASTER"""
from song import *
e = start()
# m18.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m19: the guide ends on a flick. Lift from the strip.
e.long(19, 0, end=True).air = 'AIR'

# m11: carry the lifts across the gap to the next keys.
e.line(11, 1, 11.25, 1)
e.line(15, 7, 15.25, 3)

# m14.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(14.625, 8, 'CHR')
save(e, 837, 28)
