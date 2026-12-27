"""チームメイト MASTER"""
from song import *

e = start()
# m1-11 and 77.46875-end: preserve both interlocking strips,
# including the changing inner edges of the repeated figures.
# m46: retain the two separate arcs either side of the divider.
# m54.5-55.5: each lifted tip hands off to the opposite side.
# Keep the four alternating outward lifts on the actual ends.

# 15: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(15.5, 0, 15.75, 0)
# 16, 66 and 67: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x in ((16.5, 12), (66.75, 0), (67.25, 11)):
    e.line(m, x, m+0.25, x)
# 27-32: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x in ((27.75, 0), (28.25, 0), (29.75, 11), (30.25, 11), (32.25, 0)):
    e.line(m, x, m+0.25, x)
# 28, 30 and 32: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((28.75, 0), (30.75, 11), (32.75, 11)):
    e.line(m, x, m+0.25, x)
# 43: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(43.5, 13, 44, 13)
# 62 and 65: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((62.75, 12), (65.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 374, 30)
