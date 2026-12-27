"""阿吽のビーツ MASTER"""
from song import *
e = start()
# 3: both arms rise off the chord. 8-9: the single ups have
# a full swing rest before their respective tap and loop.
e.long(10, 7).ex = True
e.long(19.75, 12).ex = True
for m, x, b, y in ((3.75, 0, 4, 4), (3.75, 11, 4, 12),
                   (8.75, 0, 8+23/24, 0), (19.5, 5, 19.75, 12),
                   (21.75, 12, 22, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
e.line(9.75, 12, 10, 7)
# 19 and 21 land on the right while the left works the slides.
# 40: leave the whole field open underneath the last broad up.
e.kind(40, 7, 'CHR')
e.line(40, 7, 40.25)

# 19-26 and 40: the mirrored swing has an opposite-hand beat
# before the reattack 97 ms after a sweep. Protect the new heads.
for m, x in ((19.875, 7), (20.375, 0), (24.625, 12), (25.625, 0),
             (26.375, 5), (26.625, 7), (40.375, 0), (40.875, 5)):
    e.kind(m, x, 'CHR')
e.long(24.5, 7).ex = True
e.long(25.5, 5).ex = True

# 10-16: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((10.25, 12, 12), (12.75, 0, 0), (13.75, 11, 12), (16, 12, 12)):
    e.line(m, x, m+0.125, y)
# 16, 36 and 37: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((16.125, 0), (36.625, 0), (37.625, 11)):
    e.line(m, x, m+0.125, x)
# 16: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(16.25, 12, 16.375, 12)
save(e, 245, 29)
