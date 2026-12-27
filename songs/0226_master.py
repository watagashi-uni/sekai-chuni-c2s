"""ロストエンファウンド MASTER"""
from song import *
e = start()
# 5 and 9: the slow intro trades the raised hand from the
# middle to the outer panel while the partner plays the other arc.
for m, x, y in ((5, 7, 1), (5.4375, 8, 13), (9, 7, 13), (9.4375, 6, 1)):
    if m in (5, 9):
        e.long(m+.125, y).ex = True
    e.line(m, x, m+.125, y)
# 12: the long open up rings until the first chord at double tempo.
e.line(12.4375, 7, 13)

# 27-31: the free side stays raised until its own vibrating arm.
# The following short strikes are new heads 82 ms off moving tips.
for m, x, b in ((27.5, 13, 27.75), (28.5, 1, 28.75), (30.5, 1, 30.875)):
    e.kind(m, x, 'CHR')
    e.long(b, x).ex = True
    e.line(m, x, b)
for m, x in ((31.1875, 3), (31.25, 12), (37.0625, 0)):
    e.long(m, x).ex = True

# 72: the outside hold and tap lift together and land in order.
# 82 and 90: both hands return to their own edges.
e.kind(72.125, 13, 'CHR')
for m, x in ((72.5, 13), (72.625, 1)):
    e.long(m, x).ex = True
    e.line(72.125, x, m, x)
e.long(82.875, 1).ex = True
for t in (82.625, 90.25):
    for x in (1, 13):
        e.kind(t, x, 'CHR')
        e.line(t, x, t+.25, x)

# 15, 62 and 92: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((15.875, 0, 0), (62, 0, 0), (92, 12, 11), (92.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 24: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(24.25, 0, 24.5, 0)
# 29 and 33: carry the right-hand flicks to the next slides while the
# left hand takes the ground notes.
for m in (29.5, 33.5):
    e.line(m, 12, m+0.375, 12)
# 31: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(31.5, 12, 31.75, 12)
# 32: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(32.5, 0, 32.75, 0)
# 45: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(45, 7, 45.375, 8)
save(e, 226, 29)
