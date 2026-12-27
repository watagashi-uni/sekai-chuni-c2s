"""flos MASTER"""
from song import *
e = start()
# m8.25: follow the guide on the floor from the non-flick head.
e.ground()

# m32: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(32, 0, 'CHR')
e.line(32, 0, 32.25)
e.kind(32, 11, 'CHR')
e.line(32, 11, 32.25, 8)

# 16 and 36: carry the right-hand slide releases to the next taps while
# the left hand takes the long notes.
for m, x, y in ((16, 13, 13), (36, 13, 8)):
    e.line(m, x, m+0.25, y)
# 20 and 40: carry the right-hand slide releases to the next taps while
# the left hand takes the long notes.
for m, x, y in ((20, 8, 13), (40, 13, 8)):
    e.line(m, x, m+0.1875, y)
# 24 and 28: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((24, 11, 13), (28, 0, 0)):
    e.line(m, x, m+0.25, y)
# 43: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(43.5, 4, 43.75, 4)
# 49: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((49, 3), (49.25, 8), (49.5, 0)):
    e.line(m, x, m+0.125, x)
# 52: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(52, 8, 52.25, 13)

# 25.5 and 45.5: the outer release leads back in and out
# through two traces. Stay on that arc and lift with the
# opposite tap at 26 and 46.
for m, x in ((25.5, 12), (45.5, 1)):
    e.guide_up(m, x, m+.5, via=(m+.125, m+.25))
save(e, 431, 27)
