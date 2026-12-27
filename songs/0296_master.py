"""カンタレラ MASTER"""
from song import *
e = start()
# 3, 10, 14 and 22: the raised arm follows the other hand's
# curve, landing in the middle or back at its own edge.
for m, x, y in ((3.75, 0, 0), (10, 12, 7), (14, 0, 5),
                (22, 0, 0), (22.375, 12, 8)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 31 and 63: two wide accents open, together then staggered.
# 32 and 40 are whole-field ups just before the next phrase.
for m, left, right in ((31.375, 31.625, 31.625), (63.375, 63.6875, 63.625)):
    e.line(m, 0, left, 0)
    e.line(m, 8, right, 12)
e.line(32, 0, 32.25)
# 40: the next phrase starts with a single centre hit.
# Land on it before the offbeat on the right.
e.line(40, 0, 40.25, 5)

# 35 and 39: the first pickup after the slide is only 69 ms
# from the moving tip. 38 has a true outside reattack.
e.kind(35+2/3, 5, 'CHR')
e.kind(39+19/24, 5, 'CHR')
e.long(38.75, 13).ex = True

# 40, 47 and 55: sustain the last lift through the break. Only
# the right hand stays up after the four alternating chords.
e.kind(40.75, 0, 'CHR')
e.line(40.75, 0, 41.125, 0)
e.kind(47.375, 8, 'CHR')
e.long(48, 8).ex = True
e.line(47.375, 8, 48, 8)
e.line(55.375, 8, 55.625, 5)

# 33: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(33.75, 11, 34.0625, 8)
# 43 and 44: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((43.5, 0, 3), (44, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 296, 29)
