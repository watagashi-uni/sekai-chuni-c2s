"""p.h. MASTER"""
from song import *
e = start()
# 2 and 6: the hand opposite each shallow arc lifts and
# comes back to the inner tap. At 12 it opens to the left.
for m, x, y in ((2, 8, 8), (6, 0, 4), (12.8125, 4, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.1875, y)
# 18, 22 and 35: let the three full-width accents ring
# over the rest, leaving the mirrored starts independent.
for m in (18, 22, 35.75):
    e.kind(m, 0, 'CHR')
    e.line(m, 0, m+.25)

# 50-51: restore the third alternating flick. A second left
# lift fits beside the right hand on the following chord.
e.air(50.875, 0, 'AUL')
save(e, 297, 29)
