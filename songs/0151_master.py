"""泡沫未来 MASTER"""
from song import *

e = start()
# m38.9375: release the left slide and strike the flashing
# strip at m39. Only the right hand lifts at m39.5. Keep
# the moving steps at m32-35 as drawn.

# 16-28 and 36: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((16, 0, 0), (20, 11, 12), (24, 11, 12), (28, 0, 0), (36, 0, 5)):
    e.line(m, x, m+0.1875, y)
# 32, 56 and 58: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((32, 0, 4), (56, 0, 0), (58, 9, 12)):
    e.line(m, x, m+0.25, y)
# 44 and 52: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((44.75, 0, 0), (52.75, 11, 9)):
    e.line(m, x, m+0.25, y)
# 45 and 53: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((45.25, 0, 0), (53.25, 9, 8)):
    e.line(m, x, m+0.25, y)
# 49: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(49.25, 12, 49.5, 8)
save(e, 151, 30)
