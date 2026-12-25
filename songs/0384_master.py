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
save(e, 384, 27)
