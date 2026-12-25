"""幸福刑 MASTER"""
from song import *
e = start()
# m39.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m26: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(26, 0, 26.25, 1)
e.line(26, 11, 26.25, 8)
e.line(28, 0, 28.25, 5)
e.line(28, 11, 28.25)
e.kind(44.75, 3, 'CHR')
e.line(44.75, 3, 45)
e.kind(45.75, 8, 'CHR')
e.line(45.75, 8, 46, 11)

# m20: keep the short zigzag under the same hand while
# the right strikes the separate tap on the last pulse.
e.follow(20.5, 0)

# m4.16667: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(4 + 64/384, 12, 'CHR')
e.kind(8 + 64/384, 11, 'CHR')
save(e, 630, 28)
