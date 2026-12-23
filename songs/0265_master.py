"""Change me MASTER"""
from song import *
e = start()
# 57 and 65: three flicks in the middle, an eighth apart, go from
# hand to hand while the free one plays the edge. The draft kept the
# last of them only.
for m, a, b in ((57.625, 'AUR', 'AUL'), (65.625, 'AUL', 'AUR')):
    e.air(m, 5, a)
    e.air(m+.125, 5, b)

# 11, 19, 35, 43 and 47: the strip at the edge ends in a flick a beat
# before the bar. The other hand plays all there is until then, so
# this one stays up and comes down on the first beat.
for m, x, y in ((11.75, 12, 12), (19.75, 0, 0), (35.75, 0, 0), (43.75, 12, 12), (47.75, 0, 0)):
    e.line(m, x, m+.25, y)
save(e, 265, 28)
