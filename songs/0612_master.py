"""Snow Fairy Story MASTER"""
from song import *
e = start()

# m49-50: each expanding arm flicks away while the next
# hand starts at the other edge. Keep all three heads.

# m38.75: the guide ends on a flick. Lift from the strip.
e.long(38.75, 11, end=True).air = 'AUR'
e.long(46.75, 0, end=True).air = 'AUL'

# m49.375: Keep the source lifts on the original hits and releases.
e.air(49.375, 9, 'AUR')
e.air(50.375, 9, 'AUR')

# m11.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(11.375, 0, 11.625, 5)
e.kind(11.375, 9, 'CHR')
e.line(11.375, 9, 11.625)
e.line(12.25, 5, 12.5, 8)
e.kind(12.25, 11, 'CHR')
e.line(12.25, 11, 12.5)
e.line(38, 0, 38.25)
e.line(38, 8, 38.25)

# 5, 6 and 9: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((5, 12, 8), (6, 1, 5), (9.75, 1, 4)):
    e.line(m, x, m+0.25, y)
# 7, 23 and 27: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7.25, 12, 8), (23.75, 0, 4), (27.75, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 10 and 25: carry the left-hand slide releases to the next taps while
# the right hand takes the offbeats.
for m in (10.75, 25.75):
    e.line(m, 0, m+0.1875, 4)
# 25: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(25.25, 11, 25.5, 8)
# 30-35: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((30.375, 11, 11), (31.375, 0, 0), (34.375, 11, 12), (35.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 38 and 46: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((38.75, 11), (46.75, 0)):
    e.line(m, x, m+0.25, x)
# 43 and 51: hold both slide releases up to the next chord.
for m, x, y in ((43, 0, 0), (43, 11, 12), (51, 0, 0), (51, 11, 11)):
    e.line(m, x, m+0.25, y)

# 62.5 and 63: two full critical attacks between alternating
# tips. Start each wide arc with the hand leaving the other wall.
e.handoff(62.5, 0, 13)
e.handoff(63, 3, 13)
save(e, 612, 27)
