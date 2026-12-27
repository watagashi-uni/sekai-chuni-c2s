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

# 13 and 15: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((13, 11), (15, 0)):
    e.line(m, x, m+0.25, x)
# 31: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(31, 11, 31.25, 11)
# 31, 61, 62, 93 and 95: sustain the slide releases over the long notes
# on the other side. Land on the next tap for that hand.
for m, x in ((31.375, 0), (61.5, 12), (62, 0), (62.5, 11), (93.375, 11), (95.375, 0)):
    e.line(m, x, m+0.25, x)
# 61: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(61, 0, 61.25, 0)
# 93 and 95: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((93, 0), (95, 11)):
    e.line(m, x, m+0.25, x)
# 109: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(109.75, 0, 110, 0)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 315, level=31)
