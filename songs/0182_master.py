"""Flyer! MASTER"""
from song import *
e = start()
# 38-39: the left hand starts the pickup; land the raised
# right hand on its own next tap.
e.line(38.875, 9, 39.5, 8)

# 52 and 68: wait through the outside rests to the matching
# accented swipe. 55: suspend the full up to the next chord.
for m, x in ((52, 1), (68, 13)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.5)
e.line(55.625, 7, 56)
e.long(56, 4).ex = True

# 71: right outside up, then left in the middle.
e.air(71.25, 12)

# 14 and 15: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((14.5, 0), (14.75, 12), (15, 0)):
    e.line(m, x, m+0.25, x)
# 15, 40, 44 and 60: hold both flicks up to the next chord.
for m, x, y in ((15.75, 0, 0), (15.75, 11, 12), (40, 0, 0), (40, 9, 12), (44, 0, 0), (44, 9, 12),
                (60, 0, 0), (60, 8, 12)):
    e.line(m, x, m+0.25, y)
# 17 and 21: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((17, 12, 8), (21, 0, 4)):
    e.line(m, x, m+0.25, y)
# 49 and 65: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((49.875, 12), (65.875, 0)):
    e.line(m, x, m+0.25, x)
# 84: hold both flicks up to the next chord.
e.line(84.75, 0, 85, 0)
e.line(84.75, 11, 85, 12)
save(e, 182, 29)
