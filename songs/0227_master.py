"""ONESELF MASTER"""
from song import *

e = start()
# m29.75/31.75: the outside tap tells which hand takes the
# middle flick. Both pairs alternate hands through the centre.
e.air(29.75, 8, 'AUR')
e.air(31.75, 8, 'AUL')
# m67-75: preserve all steps and flashes across the two paths.
# Both arms lift at m71 before the final pair of moving blocks.

# 14, 77 and 78: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((14, 12, 12), (77.5, 0, 3), (78.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 49: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(49, 0, 49.25, 0)
# 66, 75 and 76: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((66.75, 4, 1), (75.5, 13, 11), (76.5, 13, 11)):
    e.line(m, x, m+0.25, y)
# 71: carry the paired slide releases over the gap to the two new
# heads.
e.line(71, 4, 71.25, 5)
e.line(71, 8, 71.25, 9)
save(e, 227, 30)
