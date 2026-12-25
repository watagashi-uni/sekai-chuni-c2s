"""星を探して♭♭ MASTER"""
from song import *
e = start()
# m3: follow the guide on the floor from the non-flick head.
e.ground()

# m16: both hands already slide inward through these traces
# on the crossing pair. Lift only at the two outer releases.
e.cut(16.5, 0)
e.cut(16.5, 11)

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 17, 0)
e.line(16.75, 11, 17)
e.kind(32 + 1/12, 5, 'CHR')
e.line(32 + 1/12, 5, 32.25, 0)
e.kind(32 + 1/12, 12, 'CHR')
e.line(32 + 1/12, 12, 32.25, 7)
e.kind(32 + 1/3, 0, 'CHR')
e.line(32 + 1/3, 0, 32.5, 5)
e.kind(32 + 1/3, 7, 'CHR')
e.line(32 + 1/3, 7, 32.5, 12)
save(e, 761, 27)
