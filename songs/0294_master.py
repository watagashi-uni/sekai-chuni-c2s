"""それがあなたの幸せとしても MASTER"""
from song import *
e = start()

# m2: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(2, 7, 2.1875)
e.line(2, 13, 2.1875, 13)
e.line(6, 0, 6.1875)
e.line(6, 7, 6.1875, 8)
e.line(12.75, 0, 12.875, 0)
e.line(12.75, 12, 12.875, 12)
e.line(13.75, 0, 13.875, 4)
e.line(13.75, 12, 13.875)

# 0 and 4: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((0, 0, 3), (4, 13, 11)):
    e.line(m, x, m+0.125, y)
# 19: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(19, 12, 19.25, 12)
save(e, 294, 26)
