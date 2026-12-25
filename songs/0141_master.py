"""群青讃歌 MASTER"""
from song import *
e = start()

# m8: carry the lifts across the gap to the next keys.
e.line(8, 0, 8.25, 7)
e.kind(12, 0, 'CHR')
e.line(12, 0, 12.25, 5)
e.line(42, 0, 42.25, 7)

# m31.6875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(31.6875, 5, 'CHR')
save(e, 141, 27)
