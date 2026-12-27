"""サマータイムレコード MASTER"""
from song import *
e = start()

# One hand is on a slide, the other was flicked outwards and has
# half a second to itself: it stays up until its next key.
e.line(26.375, 2, 26.75, 6)
e.line(42.375, 13, 42.75, 13)
e.line(50.375, 2, 50.75, 2)
e.line(86.375, 8, 86.75, 13)

# 11, 12, 17, 35 and 77: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((11.875, 12), (12.375, 0), (17, 12), (35.875, 12), (77, 12)):
    e.line(m, x, m+0.25, x)
# 33 and 76: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((33, 0), (76.375, 11)):
    e.line(m, x, m+0.25, x)
# 57, 63, 65, 67 and 91: sustain the flicks over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((57, 0, 0), (63.75, 0, 0), (65.75, 12, 13), (67.75, 0, 0), (91.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 74: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(74.375, 0, 74.625, 0)
# 79 and 80: hold both lifts up to the next chord.
for m, x, y in ((79, 5, 3), (79, 8, 11), (80.25, 0, 0), (80.25, 13, 11)):
    e.line(m, x, m+0.25, y)
# 83: open out from the paired slide releases to the next chord.
e.line(83.5, 0, 83.75, 0)
e.line(83.5, 8, 83.75, 12)
save(e, 395, 28)
