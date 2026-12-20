"""Ready Steady MASTER"""
from song import *
e = start()
# 4 and 37: both hands lift together through a beat of rest
# and return together. The right hand in 5 lands on a new arc.
e.long(5, 7).ex = True
for x, y in ((1, 1), (12, 8)):
    e.kind(4.75, x, 'CHR')
    e.line(4.75, x, 5, y)
e.kind(37, 7, 'CHR')
e.line(37, 1, 37.25, 5)
e.line(37, 7, 37.25, 12)

# 16 and 27: consecutive ups, with the double lift at 16.75.
# In 25 and 26 leave the inner tips on the floor: the same hand
# must strike and lift again seven keys away only 130 ms later.
for m, x in ((16+7/12, 8), (16+2/3, 5), (16.75, 12), (27.25, 0), (27+5/12, 9)):
    e.air(m, x)

# 27 and 35-36: keep the outer up through the gap to its tap.
# The other hand stays down on the mirror curves in 35 and 36.
for m, x, b, y in ((27.5, 12, 27.875, 12),
                   (35.375, 1, 35.625, 5), (35.875, 13, 36.125, 9)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
save(e, 54, 29)
