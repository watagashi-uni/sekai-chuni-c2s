"""メリュー MASTER"""
from song import *
e = start()

# m25.75: Keep the repeated lifts on the outer lane. The other
# hand takes the moving keys of each chord.
e.air(25.75, 12, 'AIR')
e.air(29.75, 0, 'AIR')
e.air(62.75, 11, 'AIR')
e.air(63.625, 11, 'AIR')
e.air(63.75, 11, 'AIR')
e.air(64.75, 11, 'AIR')
e.air(65.875, 11, 'AIR')
e.air(66.75, 0, 'AIR')
e.air(67.625, 0, 'AIR')
e.air(67.75, 0, 'AIR')
e.air(68.625, 0, 'AIR')
e.air(68.75, 0, 'AIR')
e.air(69.625, 0, 'AIR')
e.air(69.75, 0, 'AIR')
e.air(70.25, 5, 'AIR')
e.air(71.625, 0, 'AIR')
e.air(72.25, 0, 'AIR')
e.air(72.25, 8, 'AIR')

# m17: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(17, 11, 'CHR')
e.line(17, 11, 17.25, 11)
e.kind(17.375, 11, 'CHR')
e.line(17.375, 11, 17.625)
e.kind(19, 0, 'CHR')
e.line(19, 0, 19.25, 0)
e.kind(19.375, 0, 'CHR')
e.line(19.375, 0, 19.625)
e.line(62, 0, 62.25, 5)
e.line(66, 12, 66.25, 7)

# 17 and 19: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((17.875, 11, 8), (19.875, 0, 5)):
    e.line(m, x, m+0.25, y)
# 62-67: sustain the flicks over the ground notes on the other side.
# Land on the next tap for that hand.
for m, x in ((62.25, 11), (63.25, 11), (66.25, 0), (67.25, 0)):
    e.line(m, x, m+0.25, x)
# 65, 69 and 71: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((65.25, 11, 11), (69.25, 0, 0), (71.75, 0, 5)):
    e.line(m, x, m+0.25, y)
# 72: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(72.375, 5, 72.625)
e.line(72.375, 13, 72.625, 8)
save(e, 218, 26)
