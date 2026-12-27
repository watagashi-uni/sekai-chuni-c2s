"""帝国少女 MASTER"""
from song import *
e = start()
# 27 and 35: the bar ends in a full-width pair flicked up, and the next
# key is half a second away. 43: the two last keys before the thin
# strips. 52: the wide strip and the staircase beside it end together
# before the first swelling strip. Both hands stay up each time and
# come down on their own next key.
e.kind(52.875, 8, 'CHR')
for m, x, end, y in ((27.75, 0, 28, 0), (27.75, 8, 28, 7),
                     (35.75, 0, 36, 0), (35.75, 8, 36, 9),
                     (43.875, 4, 44.125, 7), (43.875, 8, 44.125, 13),
                     (52.875, 8, 53.125, 4), (52.875, 11, 53.25, 10)):
    e.line(m, x, end, y)

# 4-11 and 20-23: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((4, 11, 12), (8, 0, 4), (11, 8, 12), (20, 11, 8), (23, 4, 0)):
    e.line(m, x, m+0.125, y)
# 4, 5 and 6: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4.75, 11, 8), (5.75, 0, 4), (6.75, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 9 and 21: hold both slide releases up to the next chord.
for m, x, y in ((9.9375, 0, 0), (9.9375, 12, 7), (21.9375, 0, 5), (21.9375, 12, 12)):
    e.line(m, x, m+0.1875, y)
# 11 and 23: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((11.25, 4, 0), (11.5, 8, 12), (23.25, 8, 12), (23.5, 4, 0)):
    e.line(m, x, m+0.125, y)
# 52: carry the left flick straight up to the next slide.
e.line(52, 0, 52.125, 0)
save(e, 262, 28)
