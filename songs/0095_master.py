"""威風堂々 MASTER"""
from song import *
e = start()
# 47.625 and 51.375: both hands lift at the end of the strips and again
# an eighth later, 0.23 s apart. The draft kept only the second.
e.long(47.625, 0, end=True).air = 'AIR'
for x in (0, 7):
    e.long(51.375, x, end=True).air = 'AIR'

# 29 and 62: a double flick with an empty beat after it. Up with both
# hands and down on the next pair.
for m, x, y in ((29, 0, 0), (29, 9, 7), (62, 0, 5), (62, 9, 12)):
    e.line(m, x, m+.25, y)
save(e, 95, 28)
