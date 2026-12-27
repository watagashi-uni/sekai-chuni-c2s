"""再生 MASTER"""
from song import *
e = start()

# m4: carry the lifts across the gap to the next keys.
e.line(4, 13, 4.25, 13)
e.kind(5, 4, 'CHR')
e.line(5, 4, 5.25, 0)
e.kind(8, 13, 'CHR')
e.line(8, 13, 8.25, 13)
e.kind(9, 0, 'CHR')
e.line(9, 0, 9.25, 0)

# 6, 9 and 10: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x in ((6, 0), (9.5, 13), (10, 0)):
    e.line(m, x, m+0.25, x)
# 7 and 11: carry the right-hand flicks to the next taps while the left
# hand takes the long notes.
for m, x, y in ((7, 9, 13), (11, 13, 13)):
    e.line(m, x, m+0.25, y)
# 13 and 15: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((13, 3, 0), (15, 11, 13)):
    e.line(m, x, m+0.125, y)
save(e, 142, 26)
