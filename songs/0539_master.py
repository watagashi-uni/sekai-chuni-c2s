"""イレヴンス MASTER"""
from song import *
e = start()
# m7: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the guide ends on a flick. Lift from the strip.
e.long(8, 13, end=True).air = 'AIR'
e.long(30.5, 8, end=True).air = 'AUL'

# m37.5: Keep the source lifts on the original hits and releases.
e.air(37.5, 9, 'AUR')

# m28: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(28, 9, 28.25, 12)
# 36: the broad pickup travels out to the single left tap. The right
# answers with its own lift.
e.line(36, 3, 36.25, 0)

# 12: keep the left hand up from the flick to the next hold while the
# right takes the intervening tap.
e.line(12, 0, 12.125, 4)
# 13 and 20: alternate the releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((13, 12, 8), (20.5, 0, 4)):
    e.line(m, x, m+0.125, y)
# 21: hold both slide releases up to the next chord.
e.line(21.125, 0, 21.5, 0)
e.line(21.125, 12, 21.5, 12)
# 21: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(21.875, 0, 22.125, 3)
# 24: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(24, 8, 24.25, 9)
# 40 and 44: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x in ((40.375, 0), (40.75, 0), (44.375, 9), (44.75, 8)):
    e.line(m, x, m+0.125, x)
save(e, 539, 27)
