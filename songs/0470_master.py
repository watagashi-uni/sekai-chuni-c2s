"""ハジメテノオト MASTER"""
from song import *
e = start()
# m52.4688: follow the guide on the floor from the non-flick head.
e.ground()

# m13.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.375, 13, 'CHR')
e.line(13.375, 13, 13.5)
e.kind(13.625, 8, 'CHR')
e.line(13.625, 8, 13.875, 8)

# 21: hold both hold releases up to the next chord.
e.line(21.375, 0, 21.625, 0)
e.line(21.375, 12, 21.625, 12)
# 27 and 35: carry the right flicks across the gaps to the next taps.
for m in (27, 35):
    e.line(m, 12, m+0.25, 12)
# 28-29 and 39-40: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((28, 0, 0), (29, 12, 12), (39, 8, 12), (40, 0, 0)):
    e.line(m, x, m+0.25, y)
# 30 and 34: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((30, 0), (34, 12), (34.5, 0)):
    e.line(m, x, m+0.125, x)
save(e, 470, 26)
