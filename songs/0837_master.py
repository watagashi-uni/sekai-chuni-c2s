"""ミューテーション MASTER"""
from song import *
e = start()
# m18.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m19: the guide ends on a flick. Lift from the strip.
e.long(19, 0, end=True).air = 'AIR'

# m11: carry the lifts across the gap to the next keys.
e.line(11, 1, 11.25, 1)
e.line(15, 7, 15.25, 3)

# m14.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(14.625, 8, 'CHR')

# 19: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(19, 0, 19.5, 4)
# 29 and 35: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29, 0, 4), (35, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 37, 48, 55 and 57: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((37.625, 0, 4), (48.75, 0, 0), (55.25, 11, 8), (57.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 43-49: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((43.25, 12, 9), (45.25, 0, 3), (47.25, 0, 0), (49.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 44: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(44.75, 0, 45, 1)
# 46 and 50: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((46.25, 0, 3), (50.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 52 and 54: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((52.75, 0, 1), (54.75, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 837, 28)
