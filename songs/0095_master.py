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

# 25-26 and 58-59: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((25.75, 13, 9), (26.75, 0, 4), (58.75, 0, 0), (59.75, 13, 13)):
    e.line(m, x, m+0.25, y)
# 46: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(46.75, 11, 46.9375, 11)
# 52: carry the paired flicks over the gap to the two new heads.
e.line(52.75, 0, 52.9375, 0)
e.line(52.75, 9, 52.9375, 7)
save(e, 95, 28)
