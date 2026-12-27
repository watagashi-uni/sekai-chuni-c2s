"""ラストラス MASTER"""
from song import *
e = start()

# m40.75: Keep the source lifts on the original hits and releases.
e.air(40.75, 5, 'AIR')
e.air(41.25, 5, 'AIR')

# m8: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8, 4, 8.25, 4)
e.kind(8, 8, 'CHR')
e.line(8, 8, 8.25)
e.kind(10, 0, 'CHR')
e.line(10, 0, 10.1875, 5)
e.kind(10, 11, 'CHR')
e.line(10, 11, 10.1875)
e.kind(12, 0, 'CHR')
e.line(12, 0, 12.1875)
e.kind(12, 11, 'CHR')
e.line(12, 11, 12.1875, 7)
e.kind(14, 0, 'CHR')
e.line(14, 0, 14.1875, 5)
e.kind(14, 11, 'CHR')
e.line(14, 11, 14.1875)

# 36-38 and 44-46: alternate the flicks, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((36.25, 0, 4), (38.25, 11, 8), (44.25, 0, 4), (46.25, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 40: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(40.25, 11, 40.5, 8)
# 41 and 65: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (41.875, 65.875):
    e.line(m, 0, m+0.375, 0)
# 42: bring both hands in from the outer flicks to the narrower chord.
e.line(42.75, 0, 43, 5)
e.line(42.75, 11, 43, 8)
# 66: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(66.375, 11, 66.625, 11)

# 15.625: the side hits have guides straight to the two
# critical ups. Keep the scroll jump and hold both until 16.
for x in (0, 11): e.guide_up(15.625, x, 16)
save(e, 654, 28)
