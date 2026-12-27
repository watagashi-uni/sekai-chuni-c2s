"""トワイライトライト MASTER"""
from song import *
e = start()

# m2.4583: carry the lifts across the gap to the next keys.
e.kind(2 + 11/24, 5, 'CHR')
e.line(2 + 11/24, 5, 2.75, 0)
e.kind(2 + 11/24, 13, 'CHR')
e.line(2 + 11/24, 13, 2.75, 13)
e.kind(2 + 23/24, 5, 'CHR')
e.line(2 + 23/24, 5, 3.25, 0)
e.kind(2 + 23/24, 11, 'CHR')
e.line(2 + 23/24, 11, 3.25, 13)
e.kind(3 + 11/24, 3, 'CHR')
e.line(3 + 11/24, 3, 3.75, 0)
e.kind(3 + 11/24, 8, 'CHR')
e.line(3 + 11/24, 8, 3.75, 13)

# m15: one rightward motion across the last five keys.
# The separate edge flick has no travel left at the wall.
e.kind(15.625, 11, 'CHR')
e.carry(15.625, 11, (15 + 244/384, 12, 3), (15 + 248/384, 13, 3))

# 13: hold both flicks up to the next chord.
e.line(13.75, 5, 14, 0)
e.line(13.75, 13, 14, 13)
# 14: carry both flicks to the right in parallel across the rest.
e.line(14.75, 0, 14.875, 5)
e.line(14.75, 8, 14.875, 13)
# 17: carry the left flick straight up to the next tap.
e.line(17+5/24, 0, 17+1/3, 0)
# 17: carry the left flick straight up to the next hold.
e.line(17.75, 0, 17.875, 0)
# 18: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(18+7/12, 0, 18.875, 4)
save(e, 384, 27)
