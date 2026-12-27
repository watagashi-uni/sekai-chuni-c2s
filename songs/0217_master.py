"""街 MASTER"""
from song import *
e = start()

# m48.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(48.75, 0, 'CHR')
e.line(48.75, 0, 49, 0)
e.line(48.75, 7, 49)

# 28 and 52: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((28.75, 0, 0), (52.25, 0, 5)):
    e.line(m, x, m+0.25, y)
# 32-34 and 49-51: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((32.375, 12, 8), (34.375, 0, 4), (49.25, 12, 12), (50.25, 12, 12), (51.25, 0, 0)):
    e.line(m, x, m+0.375, y)
# 36 and 44: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((36, 0), (44, 11)):
    e.line(m, x, m+0.125, x)
# 40, 42 and 50: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((40.1875, 9, 12), (40.375, 3, 0), (42.1875, 3, 0), (42.375, 9, 12), (50.75, 12, 12)):
    e.line(m, x, m+0.125, y)
save(e, 217, 27)
