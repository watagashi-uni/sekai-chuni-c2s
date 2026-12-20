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
save(e, 182, 29)
