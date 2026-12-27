"""「１」 MASTER"""
from song import *
e = start()

# m43.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(43.5, 5, 'CHR')
e.line(43.5, 5, 43.75, 4)
e.kind(43.5, 12, 'CHR')
e.line(43.5, 12, 43.75)

# 3-8: sustain the flicks over the offbeats on the other side. Land on
# the next hit for that hand.
for m, x, y in ((3.5, 0, 0), (4.25, 0, 0), (5, 12, 12), (5.75, 12, 12), (7.25, 0, 0), (8.75, 12, 9)):
    e.line(m, x, m+0.25, y)
# 26-29: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x in ((26.875, 12), (27.625, 0), (28.875, 0), (29.875, 12)):
    e.line(m, x, m+0.25, x)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(47.875, 12, 48.125, 12)
# 49 and 51: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((49, 0), (51, 12)):
    e.line(m, x, m+0.375, x)
save(e, 132, 27)
