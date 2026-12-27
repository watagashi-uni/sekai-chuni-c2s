"""STAGE OF SEKAI MASTER"""
from song import *

e = start()
# m14-15 and the mirror at m81-82: the outside taps in each
# of the first two pairs stay put. In each of the last two
# pairs they switch sides, freeing opposite hands to take
# both centre lifts even though the yellow key stays put.
for m in (14.75, 15.125, 81.75, 82.125):
    e.air(m, 7, 'AIR')

# 8: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(8, 0, 8.25, 0)
# 16: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(16, 8, 16.25, 12)
# 24 and 25: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((24.375, 0), (25.375, 12)):
    e.line(m, x, m+0.25, x)
# 47, 55, 66 and 74: hold both flicks up to the next chord.
for m in (47, 55, 66, 74):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25, 11)
# 56, 57 and 58: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((56, 12), (57, 0), (58, 12)):
    e.line(m, x, m+0.25, x)
# 83: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(83, 4, 83.25, 0)
save(e, 159, 30)
