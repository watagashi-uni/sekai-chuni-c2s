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
save(e, 386, 27)
