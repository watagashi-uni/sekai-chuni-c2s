"""金木犀 MASTER"""
from song import *
e = start()
# 3.75: put the first wide up down on the inner hit of the
# opening chord. Keep the other side as a separate tap.
e.line(3.75, 8, 4, 7)
# 26 and 48: keep the 244 ms middle pickups and the first
# right up of the shifting pair. At 50 the growing accents
# alternate hands, giving each arm two spaced lifts.
for m, x in ((26.625, 5), (26.75, 11), (48.625, 12), (50.5, 0), (50.625, 0)):
    e.air(m, x)

# 34 and 61: the tap goes up with the moving arm.
# 39-40 and 48: shift the pair before the next double strike.
for m, a, b, y in ((34, 0, 7, 12), (39.75, 7, 12, 11), (40.75, 0, 4, 11),
                    (48.75, 0, 5, 7), (61, 0, 12, 12)):
    if m != 34:
        e.kind(m, a, 'CHR')
    if m != 61:
        e.kind(m, b, 'CHR')
    e.line(m, a, m+.25, 0)
    e.line(m, b, m+.25, y)

# 45 and 55: the right hand lands before the left in both
# answer phrases. Preserve the swung offset between hands.
e.kind(45.75, 0, 'CHR')
e.line(45.75, 13, 46, 11)
e.line(45.75, 0, 46.0625, 5)
e.line(55, 11, 55+11/24, 8)
e.line(55, 0, 55.5, 4)

# 19: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(19.75, 0, 20, 0)
# 21: carry the left flick outwards to the next tap.
e.line(21, 3, 21.125, 0)
# 23: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(23.75, 4, 23+23/24)
e.line(23.75, 8, 23+23/24, 11)
# 53: open out from the paired slide releases to the next chord.
e.line(53.125, 4, 53.25, 0)
e.line(53.125, 8, 53.25, 12)
save(e, 418, 29)
