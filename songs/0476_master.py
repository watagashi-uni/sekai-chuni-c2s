"""Shadow Shadow MASTER"""
from song import *
e = start()

# m18.5: carry the lifts across the gap to the next keys.
e.kind(18.5, 0, 'CHR')
e.line(18.5, 0, 18.875, 0)
e.kind(18.5, 11, 'CHR')
e.line(18.5, 11, 18.875, 11)
e.kind(26.5, 0, 'CHR')
e.line(26.5, 0, 26.875, 0)
e.kind(26.5, 11, 'CHR')
e.line(26.5, 11, 26.875, 12)

# 21: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(21.5, 0, 21.6875, 4)
# 31 and 43: alternate the flicks over the rests, starting on the left.
for m, x, y in ((31, 0, 0), (43, 11, 8)):
    e.line(m, x, m+0.25, y)
# 32, 35 and 36: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((32, 0, 0), (32, 11, None), (35, 0, None), (35, 12, 13), (36, 0, None), (36, 13, 13)):
    e.line(m, x, m+0.25, y)
# 41: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(41, 11, 41.375, 12)
# 60: hold both flicks up to the next chord.
e.line(60.5, 0, 60.875, 0)
e.line(60.5, 11, 60.875, 11)
save(e, 476, 26)
