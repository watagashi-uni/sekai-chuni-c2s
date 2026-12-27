"""光線歌 MASTER"""
from song import *
e = start()
e.flow()

# m36: Each pair flicks twice on the same side before switching.
e.air(36, 11, 'AUR')
e.air(36.5, 0, 'AUL')
e.air(37, 8, 'AUR')
e.air(37.5, 3, 'AUL')
e.air(38, 5, 'AUR')
e.air(38.5, 5, 'AUL')
e.air(40, 5, 'AUR')
e.air(40.5, 5, 'AUL')
e.air(41, 5, 'AUR')
e.air(42, 5, 'AUR')

# m1: carry the lifts across the gap to the next keys.
e.line(1, 12, 1.5, 8)
e.line(1.5, 0, 2, 0)
e.line(2, 11, 2.5, 12)
e.kind(19.375, 3, 'CHR')
e.line(19.375, 3, 19.625, 3)
e.line(19.375, 9, 19.625, 12)

# m17.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(17.625, 4, 'CHR')

# 17.5: the eight traces shake just one cell every 27 ms.
# Stay down through every bend. The left still hits at 17.625.
e.cut(17.5, 8)
e.clear(17.5, 17.63, ('FLK',))
e.slide(*((17.5+i/64, 8+i%2, 4, i in (0, 4, 8)) for i in range(9)))

# 19: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(19.125, 3, 19.375, 3)
# 26: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(26.25, 11, 26.5, 11)
# 55 and 59: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((55.5, 0, 3), (59.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 56 and 60: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((56, 11, 8), (60, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 57 and 61: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((57, 11, 9), (61, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 634, 28)
