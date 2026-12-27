"""アンノウン・マザーグース MASTER"""
from song import *

e = start()
# m8: the six short strokes alternate hands, with a separate
# attack on each triplet subdivision. Lift on the last one.

# m48: four right-hand ups over the left-hand taps. No need
# to lose the entire run: lift on two and four (360 ms apart).
e.air(48+1/6, 12, 'AIR')
# m95-96: both hands release together for a full eighth rest
# before the next accent. Keep the three distinct attacks.

# 17-19 and 43-44: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((17.75, 8, 8), (19.75, 0, 0), (43.625, 0, 4), (44, 8, 8)):
    e.line(m, x, m+0.25, y)
# 44, 90, 92 and 116: bring each raised hand back on its next tap after
# the gap.
for m, x, y in ((44.375, 0, 0), (90.75, 12, 12), (92.75, 0, 0), (116.375, 0, 1)):
    e.line(m, x, m+0.25, y)
# 49: sustain the central hold release over the rest and land on the
# slide.
e.line(49, 4, 49.5, 7)
# 69: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(69, 0, 69.375, 3)
# 69 and 77: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((69.5, 5, 3), (77, 8, 8), (77.5, 13, 13)):
    e.line(m, x, m+0.25, y)
# 70 and 78: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((70, 0, 0), (78, 8, 13)):
    e.line(m, x, m+0.5, y)
# 96: keep both hands up from the slide releases to the next pair of
# hits.
e.line(96.5, 4, 97, 4)
e.line(96.5, 8, 97, 8)
save(e, 115, 30)
