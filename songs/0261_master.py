"""星屑ユートピア MASTER"""
from song import *

e = start()
# m23-24 and 59-61: keep both hands on separate arcs. The
# pair at m61 ends with a simultaneous lift before a wide hit.
# m74.5: protect the centre pickup. Keep the final ring whole.

# 2, 21 and 43: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((2.5, 0, 0), (21.875, 8, 12), (43.625, 8, 8)):
    e.line(m, x, m+0.25, y)
# 31 and 74: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((31, 12), (74, 0)):
    e.line(m, x, m+0.25, x)
# 43 and 53: carry the left-hand releases to the next taps while the
# right hand takes the long notes.
for m in (43.875, 53):
    e.line(m, 0, m+0.25, 0)
# 70: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(70.375, 9, 70.625, 12)
# 87: keep both hands up from the flicks to the next pair of hits.
e.line(87, 0, 87.25, 0)
e.line(87, 8, 87.25, 13)
# 109-121: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((109, 0, 0), (109, 8, 7), (113, 4, 0), (113, 8, 12), (115, 0, 5), (115, 11, 8),
                (117, 0, 5), (117, 8, 12), (121, 4, 0), (121, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 261, 30)
