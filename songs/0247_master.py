"""Copycat MASTER"""
from song import *
e = start()

# m8: carry the lifts across the gap to the next keys.
e.line(8, 5, 8.25, 0)
e.line(8, 8, 8.25, 13)
e.line(9, 5, 9.25, 0)
e.line(9, 8, 9.25, 13)
e.line(10, 5, 10.25, 5)
e.line(10, 8, 10.25, 13)

# 5 and 6: alternate the slide releases over the rests, starting on the
# left.
for m, x, y in ((5, 5, 0), (6, 8, 13)):
    e.line(m, x, m+0.25, y)
# 12 and 16: bring both hands in from the outer lifts to the narrower
# chord.
for m in (12, 16):
    e.line(m, 0, m+0.25, 5)
    e.line(m, 13, m+0.25, 8)
# 12 and 16: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((12.875, 5, 0), (16.875, 8, 13)):
    e.line(m, x, m+0.25, y)
# 37-41: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((37, 0, 5), (37, 8, 12), (38.25, 0, 5), (38.25, 8, 12), (39.25, 0, 0), (39.25, 12, 12),
                (41, 0, 5), (41, 11, 12)):
    e.line(m, x, m+0.25, y)
# 49, 50 and 51: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((49, 0, 0), (49, 11, 7), (50.25, 4, 4), (50.25, 8, 8), (51.25, 4, 5), (51.25, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 247, 25)
