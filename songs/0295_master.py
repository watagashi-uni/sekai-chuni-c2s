"""フロート・プランナー MASTER"""
from song import *
e = start()

# m2.75: carry the lifts across the gap to the next keys.
e.kind(2.75, 5, 'CHR')
e.line(2.75, 5, 3, 0)
e.kind(2.75, 12, 'CHR')
e.line(2.75, 12, 3, 12)
e.line(4.25, 0, 4.5, 0)
e.kind(4.25, 7, 'CHR')
e.line(4.25, 7, 4.5, 11)
e.kind(6.75, 0, 'CHR')
e.line(6.75, 0, 7, 0)
e.kind(6.75, 7, 'CHR')
e.line(6.75, 7, 7, 12)
e.kind(8.25, 5, 'CHR')
e.line(8.25, 5, 8.5, 0)
e.line(8.25, 12, 8.5, 11)

# 24: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(24, 0, 24.25, 0)
# 37: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(37.875, 12, 38.125, 12)
# 48 and 52: alternate the flicks over the rests, starting on the left.
for m, x, y in ((48.75, 0, 4), (52.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 54: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(54.75, 0, 55, 0)
e.line(54.75, 11, 55)
save(e, 295, 27)
