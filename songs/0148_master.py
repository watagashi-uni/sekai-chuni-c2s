"""ray MASTER"""
from song import *
e = start()

# m15.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(15.375, 0, 15.75)
e.line(15.375, 12, 15.75, 12)
e.kind(19.375, 0, 'CHR')
e.line(19.375, 0, 19.625, 4)
e.kind(19.375, 12, 'CHR')
e.line(19.375, 12, 19.625, 9)
e.line(23.375, 0, 23.75, 0)
e.line(23.375, 12, 23.75)
e.kind(27.375, 0, 'CHR')
e.line(27.375, 0, 27.75, 0)
e.kind(27.375, 12, 'CHR')
e.line(27.375, 12, 27.75, 11)

# 29: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(29.375, 0, 29.625, 0)
e.line(29.375, 12, 29.625)
# 43: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(43.5, 12, 43.75, 12)
# 45 and 47: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((45.5, 11, 12), (47.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 55: hold both flicks up to the next chord.
e.line(55.25, 0, 55.625, 4)
e.line(55.25, 8, 55.625, 9)
save(e, 148, 26)
