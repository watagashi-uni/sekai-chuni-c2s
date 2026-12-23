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
save(e, 279, 28)
