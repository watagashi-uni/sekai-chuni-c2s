"""the WALL MASTER"""
from song import *

e = start()
# m20.5 and 38.375: the two hands strike new chords together
# after an eighth rest on the right. m57.5-58.75: the arcs
# change hands, with protected pickups inside the earlier reach.
# Keep the broad return sweeps at m66 and m74.

# 13: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(13.125, 12, 13.4375, 8)
# 44, 45, 66 and 74: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((44, 0), (45, 12), (66, 12), (74, 0)):
    e.line(m, x, m+0.25, x)
# 67 and 72-78: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((67.375, 0, 3), (67.75, 11, 12), (72, 12, 12), (75.375, 11, 8), (75.75, 0, 0),
                (78, 11, 12), (78.375, 0, 0), (78.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 71: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(71.375, 0, 71.75, 0)
# 79: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(79.125, 0, 79.375, 0)
save(e, 259, 30)
