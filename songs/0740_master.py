"""羽歌 MASTER"""
from song import *
e = start()
# m69.25: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m44: the repeated up traces follow the flicks within 12 ticks.
# m60: both tails already lift through the full-width up trace.
e.cut(60 + 196/384, 8)

# m34: the guide ends on a flick. Lift from the strip.
e.long(34, 0, end=True).air = 'AUL'
e.long(38, 8, end=True).air = 'AUR'

# m26: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(26, 0, 26.25, 0)
e.line(26, 9, 26.25, 12)
e.line(56, 0, 56.25, 4)
e.line(56, 8, 56.25)
e.line(69, 0, 69.25, 0)
e.line(69, 8, 69.25)

# m27.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(27.625, 9, 'CHR')
e.long(35.5, 4).ex = True
e.kind(45.5, 9, 'CHR')
e.kind(49.4375, 8, 'CHR')
e.long(59.5, 0).ex = True
save(e, 740, 28)
