"""デーモンロード MASTER"""
from song import *
e = start()

# m54: lift from the closing strip for the central up trace.
for m in (54, 55, 56):
    e.cut(m, 5)
    e.long(m, 5, end=True).air = 'AIR'

# m17: carry the lifts across the gap to the next keys.
e.line(17, 0, 17.25, 5)
e.line(21, 0, 21.25, 7)
e.line(62, 0, 62.25, 5)

# m8/44/73/77: three ticks is 11 ms. A touch 12 ms late
# misses the unjudged end. Keep every short hold and allow
# six ticks for each, well clear of the next attack.
for bar in (8, 44, 73, 77):
    for arm in e.c.longs:
        if arm.kind == 'HLD' and arm.tick // 384 == bar and arm.last - arm.tick == 3:
            arm.points[-1] = (arm.tick + 6, *arm.points[-1][1:])
# m40/69: keep one finger down in the middle until the up flick.
for m in (40, 69):
    e.follow(m, 7)

# m12.1875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(12.1875, 5, 'CHR')
e.kind(14.1875, 13, 'CHR')
e.kind(37.75, 12, 'CHR')
e.kind(38.25, 12, 'CHR')
e.kind(39.75, 12, 'CHR')
e.kind(62.75, 5, 'CHR')
e.kind(63.25, 5, 'CHR')
save(e, 767, 28)
