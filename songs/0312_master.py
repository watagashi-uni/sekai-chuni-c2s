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

# 9-14: sustain the flicks over the ground notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((9.375, 0, 5), (9.875, 5, 0), (10.375, 0, 5), (10.875, 5, 0), (11.375, 0, 5),
                (13.375, 13, 8), (13.875, 8, 13), (14.375, 13, 8)):
    e.line(m, x, m+0.25, y)
# 14 and 15: carry the right-hand flicks to the next taps while the
# left hand takes the ground notes.
for m, x, y in ((14.875, 8, 13), (15.375, 13, 8)):
    e.line(m, x, m+0.25, y)
# 15: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(15.875, 8, 16.125, 12)
save(e, 312, 28)
