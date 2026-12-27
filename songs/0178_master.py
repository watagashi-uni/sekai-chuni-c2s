"""にっこり^^調査隊のテーマ MASTER"""
from song import *
e = start()
# m29.875. Right takes the centre swipe, leaving left for
# the full-width answer. The previous left was at 29.625.
e.air(29.875, 10, 'AUR')

# m48.125. Left follows its slide to the centre, right takes
# the edge tap. At 48.5 both hands are free for left, right,
# left on three leftward flicks, 333 ms per hand.
e.long(47.875, 2).air = 'AUR'
e.air(48.5, 2, 'AUL')
e.air(48.625, 7, 'AUL')

# m52, 64 and their mirrors at 81 and 89. Keep the wavy
# strips at full width beside the taps. The little arrows in
# m70 are individual alternating slides, each with a lift.

# 13-22: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((13.75, 8, 11), (14.25, 5, 0), (17.25, 13, 13), (21.25, 9, 9), (21.75, 0, 0),
                (22.25, 8, 11)):
    e.line(m, x, m+0.25, y)
# 16 and 76: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((16.75, 0), (76.875, 11)):
    e.line(m, x, m+0.25, x)
# 36: open out from the paired flicks to the next chord.
e.line(36, 1, 36.25, 0)
e.line(36, 9, 36.25, 12)
# 84 and 88: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((84.375, 9, 12), (88.375, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 178, 31)
