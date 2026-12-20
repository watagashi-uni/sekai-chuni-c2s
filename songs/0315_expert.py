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

# 20, 36, 48, 94 and 113-124: the tap following the opposite
# accent lands back on the moving tip after 75-79 ms. Protect the
# return without changing the length, subdivision or shape of the slides.
for m, k in ((20.6875, 4), (36.6875, 0), (48.3125, 5), (94.1875, 11),
             (113.6875, 12), (113.9375, 0), (114.375, 12), (115.9375, 12),
             (116.6875, 0), (119.9375, 7), (121.9375, 12),
             (123.6875, 12), (123.9375, 0), (124.6875, 12)):
    e.kind(m, k, 'CHR')

guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 315, level=31)
