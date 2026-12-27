"""雪がとける前に MASTER"""
from song import *
e = start()
e.flow()

# m34.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(34.25, 0, 34.5, 3)
e.line(34.25, 11, 34.5)
e.kind(35, 0, 'CHR')
e.line(35, 0, 35.375, 0)
e.kind(35, 9, 'CHR')
e.line(35, 9, 35.375, 12)
e.line(37, 0, 37.375, 3)
e.line(37, 12, 37.375, 9)
e.line(48.75, 0, 49, 0)
e.line(48.75, 12, 49, 11)

# m8.8125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(8.8125, 9, 'CHR')
e.kind(34.8125, 9, 'CHR')
e.long(50.375, 8).ex = True
e.kind(60.5625, 8, 'CHR')
e.kind(60.8125, 9, 'CHR')

# 5, 13, 14, 31 and 32: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((5, 0, 0), (13.25, 0, 4), (14.25, 11, 9), (31.75, 0, 4), (32.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 11: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(11.25, 0, 11.625, 0)
# 12: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(12.25, 11, 12.625, 11)
# 28: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(28, 12, 28.25, 11)
# 54: carry the paired slide releases over the gap to the two new
# heads.
e.line(54.75, 0, 55, 0)
e.line(54.75, 8, 55, 8)
# 56: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(56.75, 0, 57, 0)

# 43.75: two gold hits turn outwards in succession. Keep contact from
# each one to the trace that starts its strip.
for m, x, y in ((43.75, 4, 9), (43.875, 5, 0)):
    e.lead_in(m, x, 8, y)
save(e, 613, 28)
