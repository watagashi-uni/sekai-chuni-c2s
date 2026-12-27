"""こちら、幸福安心委員会です。 MASTER"""
from song import *
e = start()
# 32, 33 and 58: the hands flick by turns, 0.23 s apart, and the
# one in the middle lost its lift in the draft. 66 and 67: three wide
# flicks walk across the field, the middle one lost its lift.
for m, x in ((32.875, 7), (33.875, 7), (58.875, 13), (66+5/16, 9), (67+5/16, 7)):
    e.air(m, x)

# 18 and 19: a pair of strips swings out and is flicked up over
# half an empty bar. Stay up until the next strip or key.
# 27-28, 36 and 52: the same at the end of a phrase, both hands.
for m, x, end, y in ((18.375, 0, 18.75, 8), (18.375, 5, 18.75, 13),
                     (19.375, 8, 19.75, 0), (19.375, 13, 19.75, 12),
                     (28, 0, 28.375, 0), (28, 12, 28.375, 12),
                     (52, 0, 52.375, 0), (52, 12, 52.375, 12)):
    e.line(m, x, end, y)

# 32 and 56: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32, 0, 1), (56, 11, 11)):
    e.line(m, x, m+0.1875, y)
# 33 and 57: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((33, 11, 8), (57, 0, 4)):
    e.line(m, x, m+0.25, y)
# 36, 37, 43 and 74: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((36, 0, 0), (36, 11, 7), (37.75, 0, 0), (37.75, 12, 12), (43.75, 0, 0), (43.75, 8, 11),
                (74.75, 0, 4), (74.75, 11, 9)):
    e.line(m, x, m+0.25, y)
# 46 and 50: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((46.75, 8, 8), (50.75, 0, 3)):
    e.line(m, x, m+0.3125, y)
# 64: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(64.6875, 0, 64.8125, 0)
# 66: keep the right hand up from the flick to the next hold while the
# left follows the long note.
e.line(66.4375, 11, 66.625, 8)
save(e, 279, 28)
