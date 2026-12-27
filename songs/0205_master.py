"""踊 MASTER"""
from song import *
e = start()
# 1, 3: the outside up lasts as long as the opposite curve.
for m, x, y in ((1.25, 0, 5), (3.25, 12, 7), (3.75, 0, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+(3/8 if m != 3.75 else .25), y)

# 23/24: alternate the left and right outward flicks. 37: right
# edge, then the left hand supplies the wide accent.
e.air(23, 6, 'AUL')
e.air(24, 5, 'AUR')
e.air(37.875, 12)

# 33: trade the two lifts into the next left arc and right hold.
# 55: keep the lifted left hand ready for its matching long arc.
e.kind(33.25, 0, 'CHR')
for m, x, b, y in ((33.25, 0, 33.5, 5), (33.75, 12, 34, 7), (55, 0, 55.625, 0)):
    e.long(b, y).ex = True
    e.line(m, x, b, y)

# 53-54: each successively wider up is a real new attack.
# Alternate hands instead of tying the six strikes together.
for i in range(5):
    e.air(53.625+i/8, 7)

# 4, 29 and 30: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((4.25, 12, 12), (29.75, 8, 12), (30.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 13, 14 and 51: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((13.125, 8, 12), (14.125, 4, 0), (51.25, 0, 4)):
    e.line(m, x, m+0.125, y)
# 41 and 45: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((41.75, 8, 12), (45.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 56: keep the left hand up from the slide release to the next hold
# while the right follows the long note.
e.line(56, 0, 56.25, 0)
# 56: alternate the releases, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((56.25, 8), (56.375, 0)):
    e.line(m, x, m+0.125, x)
# 56: keep the right hand up from the hold release to the next tap
# while the left follows the long note.
e.line(56.5, 8, 56.6875, 8)
save(e, 205, 29)
