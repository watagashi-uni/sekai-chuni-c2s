"""Booo! MASTER"""
from song import *
e = start()
# 7 and 79: the three vibrating strokes are separate, moving
# one group per stroke with a tap on the other hand between.
# Protect the next heads and keep all three sets of teeth.
for m, x in ((7.5, 9), (7.75, 7), (79.5, 3), (79.75, 0)):
    e.long(m, x).ex = True
# 8-21 and 60-80: the reattacks 91 ms off a sliding tip should
# not be caught early when the hand follows the last bend.
for m, x in ((8, 7), (12.75, 5), (17.5, 5), (20.75, 12),
             (21.75, 0), (60.5, 0), (68.5, 12), (80, 0)):
    e.kind(m, x, 'CHR')

# 12: stay above the edge through the loop. 24 and 25: the
# two releases travel together but return in swing time.
e.kind(12.25, 12, 'CHR')
e.line(12.25, 12, 12+2/3, 12)
e.line(24.375, 5, 24+2/3, 0)
e.line(24.375, 12, 24.75, 7)
e.line(25.375, 7, 25+2/3, 12)
e.line(25.375, 0, 25.75, 5)

# 14: carry the left flick outwards to the next tap.
e.line(14, 0, 14.25, 0)
# 14: keep the right hand up from the flick to the next hold while the
# left takes the intervening tap.
e.line(14.25, 8, 14+2/3, 12)
# 49 and 57: alternate the flicks over the rests, starting on the left.
for m, x in ((49.75, 0), (57.25, 11)):
    e.line(m, x, m+0.25, x)
# 51: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(51, 0, 51.25, 0)
# 56 and 58: hold both lifts up to the next chord.
for m, x, y in ((56.25, 0, 0), (56.25, 12, 12), (58.25, 0, 0), (58.25, 8, 11)):
    e.line(m, x, m+0.25, y)
save(e, 320, 29)
