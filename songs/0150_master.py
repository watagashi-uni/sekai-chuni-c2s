"""トキヲ・ファンカ MASTER"""
from song import *
e = start()
# 28-33: the hand beside the long zigzag has exactly half
# a second after each up. Land it on the incoming tap or slide
# and keep the three repeated ground strikes in 30 intact.
e.kind(28.25, 13, 'CHR')
e.line(28.25, 13, 28.5, 9)
e.line(29.875, 5, 30.125, 5)
e.long(33, 8).ex = True
e.line(32.75, 9, 33, 8)

# 27 and 29: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((27.625, 12, 12), (27.875, 8, 12), (29.625, 0, 0)):
    e.line(m, x, m+0.125, y)
# 30 and 33: carry the left-hand flicks to the next hits while the
# right hand takes the long notes.
for m, x, y in ((30.375, 0, 4), (33.625, 4, 0), (33.875, 4, 0)):
    e.line(m, x, m+0.125, y)
# 36-41: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((36.5, 8, 8), (37.125, 12, 8), (37.375, 0, 4), (37.875, 4, 0), (40.5, 0, 4),
                (41.125, 0, 4), (41.375, 12, 8), (41.875, 8, 12)):
    e.line(m, x, m+0.125, y)
# 37 and 41: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((37.625, 8), (41.625, 4)):
    e.line(m, x, m+0.1875, x)
save(e, 150, 29)
