"""とても痛い痛がりたい MASTER"""
from song import *
e = start()

# 28.75-28.875: three wide side flicks 0.107 s apart, left, right, left.
# They take a hand each by turns, so the right one lifts as well.
e.air(28+13/16, 14, 'AUR')

# 57-60: one hand holds the wavering strip, the other flicks up at the
# edge and strikes further in a quarter later. It stays in the air
# between, twice on the left, then twice on the right.
for m, x, y in ((57.375, 1, 6), (58.375, 1, 4), (59.375, 14, 10), (60.375, 14, 12)):
    e.line(m, x, m+.25, y)

# 7: alternate the flicks, starting on the right. Leave the offbeats to
# the opposite hand.
for m, x, y in ((7.25, 13, 8), (7.75, 0, 4)):
    e.line(m, x, m+0.3125, y)
# 21: carry the right flick straight up to the next tap.
e.line(21.75, 11, 22, 11)
# 22: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(22.75, 1, 23.125, 0)
# 49 and 53: carry the centre flicks across the gaps to the next taps.
for m, x, y in ((49.75, 4, 4), (53.75, 4, 8)):
    e.line(m, x, m+0.25, y)
save(e, 94, 28)
