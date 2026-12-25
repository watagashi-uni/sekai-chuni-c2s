"""星に一番近い場所 MASTER"""
from song import *
e = start()
e.flow()

# m36-37: the outer hand lifts inward. The other hand takes
# the new centre strip without a flick under its head.
for m, x, direction in ((36.25, 11, 'AUL'), (36.75, 0, 'AUR'),
                        (37.25, 11, 'AUL'), (37.75, 0, 'AUR')):
    e.cut(m, x)
    e.long(m, x, end=True).air = direction

# m30.75: carry the lifts across the gap to the next keys.
e.line(30.75, 0, 31.25, 0)
e.kind(30.75, 7, 'CHR')
e.line(30.75, 7, 31.25, 7)
e.line(53 + 2/3, 0, 54, 0)
e.line(53 + 2/3, 12, 54, 12)
save(e, 681, 28)
