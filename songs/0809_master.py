"""敗走 MASTER"""
from song import *
e = start()
e.flow()

# m13: both trace heads continue the holds. Each hand
# follows its own curve until its original release.
for x in (0, 11):
    h, arm = e.long(13.5, x), e.long(13.75, x)
    h.kind = 'SLD'
    h.points += arm.points[1:]
    h.air = arm.air
    e.c.longs.remove(arm)

# m4.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.75, 3, 'CHR')
e.line(4.75, 3, 4.875)
e.kind(6.25, 11, 'CHR')
e.line(6.25, 11, 6.375, 11)
e.kind(6.75, 8, 'CHR')
e.line(6.75, 8, 6.875)
e.kind(7.75, 3, 'CHR')
e.line(7.75, 3, 7.875)

# m20.375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(20.375, 9).ex = True
save(e, 809, 27)
