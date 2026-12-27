"""on the rocks MASTER"""
from song import *
e = start()

# m6.125: Keep the source lifts on the original hits and releases.
e.air(6.125, 0, 'AIR')

# m10.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(10.375, 0, 'CHR')
e.line(10.375, 0, 10.75)
e.kind(10.375, 11, 'CHR')
e.line(10.375, 11, 10.75, 12)
e.line(33.75, 3, 34, 0)
e.line(33.75, 8, 34, 12)

# 1 and 66: carry the right-hand flicks to the next hits while the left
# hand takes the offbeats.
for m, x, y in ((1.4375, 12, 11), (66.625, 7, 12)):
    e.line(m, x, m+0.1875, y)
# 23-27 and 43-45: sustain the flicks over the ground notes on the
# other side. Land on the next tap for that hand.
for m, x in ((23.25, 0), (24.25, 12), (27.25, 12), (43.75, 12), (45.75, 0)):
    e.line(m, x, m+0.25, x)
# 24 and 75: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((24.75, 12, 11), (75.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 43: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(43.375, 0, 43.625, 0)
# 44: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(44.25, 12, 44.5, 12)
save(e, 86, 27)
