"""マトリョシカ MASTER"""
from song import *

e = start()
# m3, 49, 79: separate block gestures on opposite sides.
# Preserve the crossing staircases at m18 and both attacks
# of the split diagonal around m68.75.

# 4-9: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x, y in ((4.25, 12, 8), (4.75, 12, 8), (5.25, 12, 8), (5.75, 12, 12), (6.25, 12, 12),
                (8.25, 0, 4), (8.75, 0, 4), (9.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 9 and 10: carry the left-hand flicks to the next taps while the right
# hand takes the offbeats.
for m in (9.75, 10.25):
    e.line(m, 0, m+0.25, 0)
# 20, 22 and 23: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((20.75, 12), (22.25, 0), (23.25, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 52: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((44, 0), (52, 12)):
    e.line(m, x, m+0.25, x)
# 48: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(48.875, 0, 49.125, 0)
save(e, 221, 30)
