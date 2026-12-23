"""フロムトーキョー MASTER"""
from song import *
e = start()
# 27 and 31: both strips end in a lift and a wide flick in the middle
# follows 0.23 s later. One hand takes that, so both ends keep theirs.
for m in (27.375, 31.375):
    e.long(m, 13, end=True).air = 'AIR'

# 20.5 and 22.5: the shaking strips end in a double flick before half
# a beat of rest. Up with both hands and down on the next pair.
for m, x, y in ((20.5, 3, 5), (20.5, 9, 12), (22.5, 5, 5), (22.5, 12, 12)):
    e.line(m, x, m+.25, y)
save(e, 130, 28)
