"""フロムトーキョー MASTER"""
from song import *
e = start()
# 27 and 31: both strips end in a lift and a wide flick in the middle
# follows 0.23 s later. One hand takes that, so both ends keep theirs.
for m in (27.375, 31.375):
    e.long(m, 13, end=True).air = 'AIR'

# 20.5 and 22.5: the shaking strips end in a double flick before half
# a beat of rest. Up with both hands and down on the next pair.
for m, x, y in ((20.5, 3, 5), (20.5, 9, 12), (22.5, 5, 5), (22.5, 12, 12)):
    e.line(m, x, m+.25, y)

# 14 and 15: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((14.9375, 11, 12), (15.4375, 0, 0), (15.9375, 12, 12)):
    e.line(m, x, m+0.1875, y)
# 27: sustain the central flick over the rest and land on the tap.
e.line(27.5, 4, 27.75, 4)
# 27 and 28: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((27.9375, 11, 12), (28.4375, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 35-40: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((35.9375, 11, 12), (36.4375, 0, 0), (36.9375, 11, 12), (39.9375, 11, 8),
                (40.4375, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 48: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(48.9375, 11, 49.125, 8)
save(e, 130, 28)
