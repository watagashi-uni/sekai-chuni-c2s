"""脳天 MASTER"""
from song import *
e = start()

# m8: the narrow hold covers the centre of the gold trace.
e.cut(8.75, 7)
# m59-65: preserve the release before the return path. Leave
# three ticks for the other hand to strike at the same edge.
for m, x in ((59.5, 8), (60.5, 8), (63.5, 0), (64.5, 0), (65.5, 0)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (e.t(m)-3, *arm.points[-1][1:])

# m7.875: carry the lifts across the gap to the next keys.
e.kind(7.875, 11, 'CHR')
e.line(7.875, 11, 8.25, 11)

# m65.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(65.25, 5, 'CHR')
save(e, 545, 27)
