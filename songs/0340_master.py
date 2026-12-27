"""とても素敵な六月でした MASTER"""
from song import *
e = start()
# 4 and 44: the paired ups over the broad fan ring out.
# Only the last double up in the three-hit reprise is held.
for m, b in ((4.625, 5), (44.5, 45)):
    e.line(m, 0, b, 0)
    e.line(m, 9, b, 12)

# 28: one arm stays high over the other slide. 36: both lift.
e.long(29, 4).ex = True
e.line(28.5, 0, 29, 4)
e.long(37, 7).ex = True
e.line(36.5, 0, 37, 0)
e.line(36.5, 11, 37, 7)

# 82, 86 and 90: the three half-measure breaks carry the
# two arms to their own next chord, first in place then across.
e.kind(86, 0, 'CHR')
for m, a, b, x in ((82, 5, 12, 5), (86, 0, 7, 5), (90, 0, 7, 4)):
    e.line(m, a, m+.5, x)
    e.line(m, b, m+.5, 12)

# 120: open from the paired curves. The six-measure taper
# at 125 is a single continuous stroke, kept to its narrow tip.
e.long(121, 0).ex = True
e.line(120.625, 3, 121, 0)
e.line(120.625, 8, 121, 12)

# 45, 46 and 54: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((45, 12), (46, 0), (54, 12)):
    e.line(m, x, m+0.5, x)
# 47: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(47, 0, 47.25, 0)
# 47-48 and 55-56: sustain the slide releases over the long notes on
# the other side. Land on the next tap for that hand.
for m, x, y in ((47.5, 12, 12), (48, 0, 4), (55.5, 0, 0), (56, 12, 8)):
    e.line(m, x, m+0.25, y)
# 53: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(53, 0, 53.5, 0)
# 55: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(55, 12, 55.25, 12)
save(e, 340, 29)
