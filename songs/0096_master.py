"""from Y to Y MASTER"""
from song import *
e = start()

# m4.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.625, 0, 'CHR')
e.line(4.625, 0, 4.875, 0)
e.line(4.625, 5, 4.875, 8)
e.line(5.625, 7, 5.875, 4)
e.kind(5.625, 12, 'CHR')
e.line(5.625, 12, 5.875)

# 12: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(12.625, 12, 12.875, 12)
# 13: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(13.625, 0, 13+23/24, 4)
# 28, 36 and 50: hold both flicks up to the next chord.
for m, x, y in ((28, 0, 1), (28, 12, 11), (36, 0, 1), (36, 12, 11), (50.5, 0, 4), (50.5, 12, 8)):
    e.line(m, x, m+0.125, y)
# 32-35 and 49: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((32.25, 12, 12), (33.25, 0, 4), (35.375, 0, 0), (49, 12, 8)):
    e.line(m, x, m+0.125, y)
# 49: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(49.75, 4, 49+11/12, 3)
# 55: hold both slide releases up to the next chord.
e.line(55.625, 0, 55.875, 0)
e.line(55.625, 12, 55.875, 12)
# 56: alternate the slide releases over the rests, starting on the
# left.
for m, x, y in ((56+5/24, 0, 4), (56+17/24, 8, 13)):
    e.line(m, x, m+1/6, y)
save(e, 96, 27)
