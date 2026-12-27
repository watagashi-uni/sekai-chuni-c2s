"""独りんぼエンヴィー MASTER"""
from song import *
e = start()

# m29.625: Keep the source lifts on the original hits and releases.
e.air(29.625, 0, 'AUL')
e.air(31.625, 0, 'AUL')
e.air(33.625, 11, 'AUR')
e.air(36.125, 12, 'AIR')

# m17.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 3)
e.kind(17.5, 5, 'CHR')
e.line(17.5, 5, 17.75, 11)
e.kind(25.5, 5, 'CHR')
e.line(25.5, 5, 25.75, 3)
e.kind(25.5, 13, 'CHR')
e.line(25.5, 13, 25.75, 8)
e.line(27.5, 0, 27.75)
e.line(27.5, 8, 27.75)

# 28, 30 and 32: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((28.625, 8, 12), (30.625, 4, 1), (32.625, 4, 0)):
    e.line(m, x, m+0.25, y)
# 36: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(36.5, 0, 36.75, 5)
save(e, 74, 26)
