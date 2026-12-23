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
save(e, 262, 28)
