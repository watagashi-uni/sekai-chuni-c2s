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
save(e, 200, 28)
