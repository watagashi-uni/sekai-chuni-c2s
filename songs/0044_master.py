"""Hand in Hand MASTER"""
from song import *
e = start()
# 15 and 59: both hands are flicked up on the same beat and
# nothing is played for a quarter: they stay up and come down
# together on the heads of the next phrase.
for m, x, y in ((15.75, 0, 5), (15.75, 12, 12), (59.75, 0, 0), (59.75, 12, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
for m, x in ((16, 5), (60, 0), (60, 12)):
    e.long(m, x).ex = True

# 26 and 27: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((26, 9, 12), (26.5, 3, 0), (27, 9, 12)):
    e.line(m, x, m+0.125, y)
# 43: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((43.5, 0, 4), (43.75, 12, 8)):
    e.line(m, x, m+0.125, y)
# 45 and 49: alternate the flicks over the rests, starting on the left.
for m, x, y in ((45.75, 0, 0), (49.75, 8, 9)):
    e.line(m, x, m+0.25, y)
# 56: alternate the flicks, starting on the left. Leave the ground
# notes to the opposite hand.
for m, x, y in ((56, 0, 4), (56.5, 12, 8)):
    e.line(m, x, m+0.125, y)
# 57: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(57, 4, 57.125, 0)
save(e, 44, 28)
