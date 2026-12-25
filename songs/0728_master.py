"""スターダストレイン MASTER"""
from song import *
e = start()
e.flow()

# m20.75: carry the lifts across the gap to the next keys.
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21, 5)

# m28.5: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(28.5, 0).ex = True
save(e, 728, 27)
