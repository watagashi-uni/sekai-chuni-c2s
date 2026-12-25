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
save(e, 825, 28)
