"""What's up? Pop! EXPERT"""
from song import *
from draft import guard
e = start()
# 13.75 and 29.75: the lifting hand is free until its next
# pickup while the opposite curve returns. At 72.5 both hands
# come back onto the matching gold taps after the rest.
e.line(13.75, 6, 14.25, 12)
e.line(29.75, 1, 30.125, 1)
for k in (6, 13):
    e.kind(72.5, k, 'CHR')
    e.line(72.5, k, 73, k)
# 33-34, 37-38 and 66.75: two independent curves meet at
# adjacent keys. At 127.5 there is even a 16th rest between
# the two strikes on the same side. Retain every original
# pickup and protect the returning hand as it leaves the tip.
e.long(127.5, 1).ex = True
e.kind(127.6875, 7, 'CHR')
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 315, level=31)
