"""ウミユリ海底譚 MASTER"""
from song import *
e = start()

# 29 and 45: both hands go up from the two halves of the field and
# nothing is played for half a second. Stay in the air until the next
# keys; the wide hold at 29.25 is a landing too.
e.long(29.25, 8).ex = True
for m, x, y in ((29, 0, 0), (29, 8, 8), (45.75, 0, 0), (45.75, 8, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 23: carry the left flick inwards to the next tap.
e.line(23, 0, 23.25, 4)
# 24: hold both releases up to the next chord.
e.line(24.5, 4, 24.75, 0)
e.line(24.5, 8, 24.75, 8)
# 36 and 37: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((36.75, 12, 11), (37, 0, 0), (37.25, 11, 11)):
    e.line(m, x, m+0.1875, y)
# 46: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((46, 11, 12), (46.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 47: alternate the flicks over the rests, starting on the right.
for m, x, y in ((47, 11, 8), (47.25, 0, 3), (47.5, 11, 8), (47.75, 0, 0)):
    e.line(m, x, m+0.125, y)
save(e, 75, 28)
