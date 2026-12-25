"""すれすれ MASTER"""
from song import *
e = start()
# m0: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m3: the guide starts on a separate tap beside the left
# release. Keep the new strike even though the edges touch.

# m14.8333: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(14 + 5/6, 0, 'CHR')
e.line(14 + 5/6, 0, 14 + 23/24, 3)
e.line(14 + 5/6, 5, 14 + 23/24)
e.line(32.75, 0, 32.875)
e.line(32.75, 12, 32.875, 13)
save(e, 442, 26)
