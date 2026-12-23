"""Wonder Style MASTER"""
from song import *
e = start()
# 28.75: the swing of three strips ends in a double lift with a beat of
# rest before the next part. Both hands stay up and come down on its
# opening pair. (12.75 looks the same but has a tap in that rest.)
e.line(28.75, 1, 29, 1)
e.line(28.75, 13, 29, 13)
# 37-40: one hand goes up twice a bar and has nothing else, the other
# one plays small keys and a narrow strip. From the first lift of each
# bar that hand stays up until the second one.
for m, x in ((37.25, 13), (38.25, 9), (39.25, 1), (40.25, 5)):
    e.line(m, x, m+.5, x)
save(e, 362, 28)
