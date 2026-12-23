"""シャルル MASTER"""
from song import *
e = start()

# 8 and 12: both hands swipe outwards on the last beat before a new
# part, and nothing else is played until its first beat, 0.41 s later.
# Let them stay in the air for it. The other swipes keep a plain AIR.
for m, x, y in ((8.75, 0, 0), (8.75, 9, 8), (12.75, 5, 0), (12.75, 12, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
save(e, 19, 28)
