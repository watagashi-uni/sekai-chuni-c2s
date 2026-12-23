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
save(e, 255, 28)
