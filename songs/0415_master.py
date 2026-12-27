"""ラッキー☆オーブ MASTER"""
from song import *
e = start()

# 26, 28 and 30: every tap of the climb is flicked outwards, 0.24 s
# apart in one hand while the other taps along. The draft kept one of them.
e.air(26.125, 8, 'AUR'); e.air(26.25, 10, 'AUR')
e.air(28.5, 4, 'AUL')
e.air(30.5, 6, 'AUL'); e.air(30.5, 13, 'AUR')

# 14 and 56 (mirrored) and 34: both strips end on a flick and nothing
# is struck before the next pair, one to each hand.
e.line(14, 2, 14.25, 6); e.line(14, 8, 14.25, 13)
e.line(56, 6, 56.25, 2); e.line(56, 13, 56.25, 8)
e.line(34, 2, 34.375, 2); e.line(34, 7, 34.375, 7)

# 5 and 6: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((5, 11, 12), (5.5, 0, 0), (6, 11, 12), (6.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 14 and 55: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((14.5, 12, 8), (55.5, 12, 9)):
    e.line(m, x, m+0.125, y)
# 15 and 57: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((15, 0), (57, 12)):
    e.line(m, x, m+0.25, x)
# 15 and 57: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((15.25, 12), (15.5, 0), (57.25, 0), (57.5, 11)):
    e.line(m, x, m+0.25, x)
# 47 and 48: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((47, 0, 0), (47.5, 11, 12), (48, 0, 0), (48.5, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 415, 28)
