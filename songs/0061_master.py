"""携帯恋話 MASTER"""
from song import *
e = start()

# 16 and 20: alternate the flicks over the rests, starting on the left.
for m, x in ((16.875, 0), (20.875, 12)):
    e.line(m, x, m+0.25, x)
# 61: alternate the flicks over the rests, starting on the right.
for m, x in ((61, 8), (61.375, 0)):
    e.line(m, x, m+0.25, x)
# 61: hold both flicks up to the next chord.
e.line(61.75, 0, 62.125, 0)
e.line(61.75, 8, 62.125, 12)
# 68: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(68.875, 0, 69.1875, 4)
# 69 and 70: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((69.875, 0), (70.875, 12)):
    e.line(m, x, m+0.25, x)
save(e, 61, 29)
