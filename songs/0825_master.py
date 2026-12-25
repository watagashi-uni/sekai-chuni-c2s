"""ディスコティックブルー MASTER"""
from song import *
e = start()
e.flow()

# m29-31: lift on each wide tap and leave the right slide free.
for m, w in ((29.25, 11), (29.75, 11), (30.25, 12), (31.25, 16), (31.75, 16)):
    e.cut(m, 2)
    e.place(m, 0, 0, w)
    e.air(m, 0)
# m57: both strips cover the first trace of the contraction.
e.cut(57.375, 5)

# m0: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(0, 1, 0.375, 3)
e.line(0, 9, 0.375)
e.line(34, 0, 34.375, 3)
e.line(34, 13, 34.375)

# m62.4375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(62.4375, 4).ex = True
save(e, 825, 28)
