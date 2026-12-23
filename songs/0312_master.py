"""ココロ MASTER"""
from song import *
e = start()
# 66: two pairs in a row are flicked up, 0.21 s apart, inner and then
# outer. The draft kept the second one only.
e.air(66.75, 3)
e.air(66.75, 8)

# 34-46: each phrase ends in two gold keys, the outer one flicked up.
# That hand goes over to the middle key on the bar while the other
# one leaves the middle for the edge.
for m, x in ((34.75, 0), (36.75, 0), (38.75, 13), (42.75, 13), (44.75, 13), (46.75, 0)):
    e.line(m, x, m+.25, 7)
# 75: both closing strips are flicked up before the coda.
e.line(75.5, 7, 76, 0)
e.line(75.5, 13, 76, 13)
save(e, 312, 28)
