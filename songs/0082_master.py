"""alive MASTER"""
from song import *
e = start()
# 10: three lifts climb in eighths while the right hand fills
# the sixteenths between them. The first is as far from the
# second as the second from the third: it lifts as well.
e.air(10, 0)

# 9, 45 and 49: a sweep handed from left to right ends in a
# lift at the right edge. That hand stays up until its next
# key while the left one plays on.
e.line(9, 12, 9.25, 12)
e.line(45, 12, 45+3/16, 8)
e.line(49, 12, 49.375, 12)

# 50 and 57: here both hands go up on the accent, have the
# field to themselves and land together.
for m, x, n, y in ((50.75, 0, 51, 5), (50.75, 8, 51, 12),
                   (57, 0, 57+3/16, 0), (57, 12, 57+3/16, 12)):
    e.line(m, x, n, y)
save(e, 82, 28)
