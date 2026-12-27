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

# 30 and 31: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((30.875, 0, 0), (31.375, 11, 12)):
    e.line(m, x, m+0.25, y)
# 43, 47 and 51: open out from the paired flicks to the next chord.
for m in (43.75, 47.75, 51.75):
    e.line(m, 4, m+0.25, 0)
    e.line(m, 8, m+0.25, 12)
# 54: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(54.875, 11, 55.25, 11)
# 61 and 62: alternate the flicks over the rests, starting on the
# centre.
for m, x in ((61.875, 5), (62.875, 3)):
    e.line(m, x, m+0.25, x)
# 63: sustain the central flick over the rest and land on the slide.
e.line(63.75, 0, 64, 0)
save(e, 141, 27)
