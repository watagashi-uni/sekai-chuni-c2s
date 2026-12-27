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

# 16.5: the two short blocks start on critical traces. Rub
# the four full-width pulses in alternating directions before
# settling into the last held block.
for m in (16.5, 16+2/3):
    e.long(m, 0).ex = True
for i, way in enumerate('LRLR'):
    e.note(16+(19+i)/24, 0, ('FLK',)).flick = way

# 36, 40 and 59: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x, y in ((36.75, 0, 0), (40.75, 8, 12), (59, 0, 0)):
    e.line(m, x, m+0.25, y)
# 53 and 54: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((53.25, 13, 11), (54.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 54: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(54.75, 0, 55, 0)
# 64: sustain the central slide release over the rest and land on the
# tap.
e.line(64.5, 7, 64.75, 8)
# 65: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(65, 11, 65.25, 13)

# 1.5 and 5.5: the two-key centre tap leads into the diagonal just
# six ticks later. Leave the opposite edge tap on the beat.
e.lead_in(1.5, 7, 6, 5)
e.lead_in(5.5, 7, 6, 8)
save(e, 740, 28)
