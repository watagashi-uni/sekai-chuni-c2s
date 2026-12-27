"""夜もすがら君想ふ MASTER"""
from song import *
e = start()
# 50, 54, 78 and 87: flicks on every eighth, 0.20 s apart, that go
# from hand to hand. The draft thinned them out; no hand has more
# than two in a row and the other one takes the keys between.
for m, x in ((50.625, 0), (54.75, 11), (54.875, 5), (78.125, 5), (87.25, 3)):
    e.air(m, x)

# 36: the two strips are flicked at their ends, one after the other,
# before a rest. 50 and 73: a full-width pair is flicked at the end
# of a phrase. 86: the last rest of the song. Both hands stay up and
# land together on the next keys.
for m, x, end, y in ((36.125, 4, 36.5, 0), (36.25, 8, 36.5, 12),
                     (50.75, 0, 51, 0), (50.75, 8, 51, 11),
                     (73.375, 0, 73.625, 0), (73.375, 8, 73.625, 12),
                     (86.75, 0, 87.25, 3), (86.75, 11, 87.125, 8)):
    e.line(m, x, end, y)

# 4, 71 and 81: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((4.875, 11, 12), (71.875, 0, 0), (81.375, 3, 4)):
    e.line(m, x, m+0.25, y)
# 28, 63 and 64: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((28.25, 0, 4), (28.25, 8, None), (63.875, 0, None), (63.875, 12, 8), (64.375, 0, 3),
                (64.375, 11, None), (64.875, 0, None), (64.875, 8, 8)):
    e.line(m, x, m+0.25, y)
# 48, 50 and 53: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((48, 11, 8), (48.375, 0, 4), (50.25, 11, 11), (53.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 66, 67 and 70: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((66.375, 0), (67, 11), (70.375, 11), (70.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 255, 28)
