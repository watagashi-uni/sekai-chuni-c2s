"""青色絵具 MASTER"""
from song import *
e = start()

# m19: carry the lifts across the gap to the next keys.
e.kind(19, 12, 'CHR')
e.line(19, 12, 19.375, 13)

# m26: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(26, 11, 'CHR')
e.kind(73 + 208/384, 9, 'CHR')
e.kind(76 + 208/384, 9, 'CHR')
e.kind(79 + 304/384, 9, 'CHR')

# 11 and 15: alternate the slide releases over the rests, starting on
# the left.
for m, x in ((11.6875, 0), (15.6875, 12)):
    e.line(m, x, m+0.1875, x)
# 12 and 16: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((12.5, 0), (16.5, 12)):
    e.line(m, x, m+0.25, x)
# 30: carry the right flick straight up to the next tap.
e.line(30.875, 12, 31.125, 12)
# 37 and 61: carry the centre flicks across the gaps to the next taps.
for m, x, y in ((37, 4, 7), (61, 4, 5)):
    e.line(m, x, m+0.125, y)
# 45: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(45.25, 0, 45.375, 0)
# 65: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(65, 11, 65.125, 12)
save(e, 232, 27)
