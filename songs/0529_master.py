"""カルチャ MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 16: the strips go from hand to hand, left out to the middle, then
# right on from there. They only touch at a corner, and the second
# one is a new strike: a key of space keeps its head.
arm = e.long(16.5, 0)
arm.points[-1] = (e.t(16.625), 4, 3, True)

# 29, 37 and 61: both hands flick up, and the next key is a pair
# again a beat later.
for m, x, y, a, b in ((29.125, 4, 8, 0, 8), (37.75, 0, 11, 0, 11), (61.125, 4, 8, 4, 12)):
    e.line(m, x, m+.25, a)
    e.line(m, y, m+.25, b)

# 12 and 64-70: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((12, 0, 0), (64, 0, 0), (66, 0, 0), (70, 11, 12)):
    e.line(m, x, m+0.25, y)
# 12, 66 and 70: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((12.25, 12, 12), (66.25, 11, 12), (66.5, 0, 0), (70.25, 0, 0), (70.5, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 529, 28)
