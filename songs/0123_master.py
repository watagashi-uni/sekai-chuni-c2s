"""どりーみんチュチュ MASTER"""
from song import *
e = start()
# 27, 31, 35, 39, 40 and 60: one hand goes up on every eighth, 0.23 s
# apart, while the other plays a short hold with each. The draft kept
# one lift in four or two. At 39 and 40 the hands change half way.
for m, keys in ((27, (9, 10, 12)), (31, (13, 12, 10)), (35, (5, 4, 2)), (60, (1, 2, 4))):
    for i, x in enumerate(keys):
        e.air(m+(i+1)/8, x)
for m, x in ((39.125, 1), (39.375, 12), (40.125, 13), (40.375, 2)):
    e.air(m, x)

# 15.75 and 50.5: both hands go up at the end of a phrase with
# nothing until the next pair.
e.line(15.75, 0, 16, 0)
e.line(15.75, 12, 16, 12)
e.line(50.5, 0, 50.875, 0)
e.line(50.5, 8, 50.875, 12)
save(e, 123, 28)
