"""ヒビカセ MASTER"""
from song import *
e = start()
# 40.625 to 40.875: the left hand flicks three times, 0.21 s apart,
# between the right hand's sixteenths. The draft kept the last one.
e.air(40.625, 0)
e.air(40.75, 3)

# 4.75 and 8.75: the opening phrases end in a double lift before an
# empty beat. Up with both hands and down on the next pair.
for m, x, y in ((4.75, 0, 0), (4.75, 11, 13), (8.75, 0, 4), (8.75, 12, 8)):
    e.line(m, x, m+.25, y)

# 8: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(8.125, 8, 8.3125, 8)
# 45: hold both slide releases up to the next chord.
e.line(45.6875, 0, 45.875, 1)
e.line(45.6875, 12, 45.875, 11)
# 47 and 55: hold both slide releases up to the next chord.
for m, x, y in ((47.1875, 5, 0), (47.1875, 8, 12), (47.6875, 0, 4), (47.6875, 13, 9), (55.1875, 5, 0),
                (55.1875, 8, 12), (55.6875, 0, 4), (55.6875, 13, 9)):
    e.line(m, x, m+0.1875, y)
save(e, 109, 28)
