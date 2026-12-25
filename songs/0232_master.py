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
save(e, 232, 27)
