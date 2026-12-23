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
save(e, 109, 28)
