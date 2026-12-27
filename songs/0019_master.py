"""シャルル MASTER"""
from song import *
e = start()

# 8 and 12: both hands swipe outwards on the last beat before a new
# part, and nothing else is played until its first beat, 0.41 s later.
# Let them stay in the air for it. The other swipes keep a plain AIR.
for m, x, y in ((8.75, 0, 0), (8.75, 9, 8), (12.75, 5, 0), (12.75, 12, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 22: carry the right flick outwards to the next tap.
e.line(22.4375, 9, 22.625, 12)
# 36 and 44: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((36, 0), (44, 11)):
    e.line(m, x, m+0.25, x)
# 36 and 44: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((36.25, 11), (36.5, 0), (36.75, 11), (44.25, 0), (44.5, 11), (44.75, 0)):
    e.line(m, x, m+0.25, x)
# 38: keep both hands up from the slide releases to the next pair of
# hits.
e.line(38.75, 0, 39.125, 0)
e.line(38.75, 12, 39.125, 7)
save(e, 19, 28)
