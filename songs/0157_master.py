"""マシュマリー MASTER"""
from song import *
e = start()
# 26, 41-42 and 49-50: protect the same-place tap 82 ms after the arc.
for m in (26.1875, 42.1875, 49.1875):
    e.kind(m, 7, "CHR")
for m in (41.1875, 50.1875):
    e.kind(m, 5, 'CHR')
# 46: the right up lasts to the next hold while the left
# hand follows the short arc. The hold still starts on 46.75.
e.kind(46.375, 12, 'CHR')
e.long(46.75, 12).ex = True
e.line(46.375, 12, 46.75)
# 52: the centre tip and the right tap lift with separate hands.
e.long(52.5, 7).air = 'AUR'

# 8, 9 and 11: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x in ((8, 12), (9.25, 0), (9.75, 0), (11.25, 12), (11.75, 12)):
    e.line(m, x, m+0.25, x)
# 56-59: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((56.25, 12, 12), (56.75, 0, 0), (57.25, 12, 12), (57.75, 0, 4), (58.25, 8, 8),
                (58.75, 4, 4), (59.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 73: keep the left hand up from the flick to the next slide while the
# right takes the two taps.
e.line(73.5, 5, 74, 5)
# 94: hold both flicks up to the next chord.
e.line(94.875, 0, 95.125, 5)
e.line(94.875, 13, 95.125, 12)
save(e, 157, 29)
