"""キラピピ★キラピカ MASTER"""
from song import *
e = start()

# m53.1875: carry the lifts across the gap to the next keys.
e.line(53.1875, 0, 53.5, 0)
e.line(53.1875, 8, 53.5, 11)

# m16.5625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(16.5625, 13, 'CHR')
e.kind(33.6875, 5, 'CHR')

# 27: carry the right flick straight up to the next tap.
e.line(27.5, 11, 27.6875, 11)
# 28, 48 and 49: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((28, 0, 0), (48.5, 0, 3), (49, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 29: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(29, 12, 29.1875, 12)
# 43: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(43.5, 0, 43.6875, 0)
# 44 and 45: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((44.25, 0, 0), (45.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 46: carry the left flick straight up to the next tap.
e.line(46.75, 1, 47, 3)
# 59: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(59.125, 8, 59.5, 8)
save(e, 386, 27)
