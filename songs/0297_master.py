"""p.h. MASTER"""
from song import *
e = start()
# 2 and 6: the hand opposite each shallow arc lifts and
# comes back to the inner tap. At 12 it opens to the left.
for m, x, y in ((2, 8, 8), (6, 0, 4), (12.8125, 4, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.1875, y)
# 18 and 22: the centre arm returns to the slide while
# the outside tap starts independently. Reverse the hands.
e.line(18, 0, 18.25, 5)
e.line(22, 0, 22.25, 7)
# 35.75: the last full-width up has a single full-width
# answer. Land on its beat before the short right pickup.
e.line(35.75, 0, 36, 0)

# 50-51: restore the third alternating flick. A second left
# lift fits beside the right hand on the following chord.
e.air(50.875, 0, 'AUL')
save(e, 297, 29)
