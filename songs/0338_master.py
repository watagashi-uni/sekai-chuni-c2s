"""Where shall we go? MASTER"""
from song import *
e = start()

# m13.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.25, 0, 'CHR')
e.line(13.25, 0, 13.5, 0)
e.line(13.25, 5, 13.5)
e.line(14.25, 5, 14.5)
e.kind(14.25, 12, 'CHR')
e.line(14.25, 12, 14.5, 7)

# 18: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(18+2/3, 0, 18+11/12, 0)
e.line(18+2/3, 12, 18+11/12)
# 19: hold both lifts up to the next chord.
e.line(19+11/12, 0, 20+5/12, 0)
e.line(19+11/12, 12, 20+5/12, 12)
save(e, 338, 26)
