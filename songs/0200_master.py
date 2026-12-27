"""ガランド MASTER"""
from song import *
e = start()
# 19.625: two flicks to the left, then two to the right 0.21 s later.
# The draft lost the first one on the right side, a strip's tail.
e.long(19.625, 12, end=True).air = 'AUL'

# 9 and 17: the outer hand flicks as the middle hold ends. It has a beat
# free before the fast alternation, which the other hand starts.
e.line(9, 0, 9.25, 0)
e.line(17, 11, 17.25, 5)
# 29.75: the section closes on a double flick and an empty beat. Up with
# both hands, down on the first pair of the next one.
e.line(29.75, 0, 30, 0)
e.line(29.75, 11, 30, 8)

# 5 and 13: hold both lifts up to the next chord.
for m in (5, 13):
    e.line(m, 0, m+0.125, 0)
    e.line(m, 12, m+0.125, 12)
# 18: carry the right flick straight up to the next tap.
e.line(18, 9, 18+5/24, 8)
# 21, 33, 45 and 47: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((21, 9, 12), (33, 0, 0), (45, 0, 0), (47, 11, 11)):
    e.line(m, x, m+0.125, y)
# 42: open out from the paired flicks to the next chord.
e.line(42.75, 4, 42.875, 0)
e.line(42.75, 8, 42.875, 12)
# 45 and 47: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((45.75, 12), (47.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 200, 28)
