"""イレヴンス MASTER"""
from song import *
e = start()
# m7: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the guide ends on a flick. Lift from the strip.
e.long(8, 13, end=True).air = 'AIR'
e.long(30.5, 8, end=True).air = 'AUL'

# m37.5: Keep the source lifts on the original hits and releases.
e.air(37.5, 9, 'AUR')

# m28: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(28, 9, 28.25, 12)
e.line(36, 3, 36.25)
save(e, 539, 27)
