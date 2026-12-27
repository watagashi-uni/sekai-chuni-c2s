"""ドゥーマー MASTER"""
from song import *
e = start()
e.flow()

# m23.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(23.75, 0, 'CHR')
e.line(23.75, 0, 24, 3)
e.kind(23.75, 12, 'CHR')
e.line(23.75, 12, 24)
e.kind(41.75, 0, 'CHR')
e.line(41.75, 0, 42, 0)
e.line(41.75, 7, 42, 7)
e.kind(51.75, 0, 'CHR')
e.line(51.75, 0, 52)
e.kind(51.75, 12, 'CHR')
e.line(51.75, 12, 52, 9)

# 6 and 7: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((6, 9, 13), (6.5, 3, 0), (7, 9, 13)):
    e.line(m, x, m+0.1875, y)
# 7: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(7.5, 3, 7.75, 0)
save(e, 775, 27)
