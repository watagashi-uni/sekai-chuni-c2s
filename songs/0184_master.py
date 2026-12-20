"""Hello,world! MASTER"""
from song import *
e = start()
# 15: alternating ups leave one hand to play the middle.
# 41-45: land on the next outside hit before the long arcs.
for m, x, y in ((15.125, 1, 1), (15.375, 13, 13), (15.625, 1, 1),
                (41, 13, 13), (43, 1, 1), (45, 13, 9)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 65-68: keep the original repeated presses rather than holding
# through them. Join only the last up of each side to the return
# chord, then alternate above the centre taps in 67 and 68.
for m, x, y in ((65.75, 1, 1), (66.75, 13, 9), (67, 1, 5),
                (67.25, 13, 9), (67.5, 1, 5), (67.75, 13, 13),
                (68, 1, 1), (68.25, 13, 13)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
save(e, 184, 29)
