"""あったかいと MASTER"""
from song import *
e = start()
# 13: the left up rings for a measure after the wide arc.
e.kind(13, 0, "CHR")
e.line(13, 0, 14, 0)
# 33: guard the left tap 84 ms after the sliding hand arrives.
e.kind(33.8125, 0, 'CHR')

# 43 and 83: keep the free hand up across the sweep. The
# moving hand joins it at the tip and both come back together.
for m, x, y, z in ((43, 8, 12, 8), (83, 0, 0, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.75, y)
    e.line(m+.5, z, m+.75, 5)

# 48, 56 and their reprise: the second outward release precedes
# a strong paired up. Land on the outer hold or slide and its tap.
for m, x, hand, a, b in ((48, 5, 'AUL', 0, 12), (56, 5, 'AUR', 12, 0),
                         (88, 4, 'AUL', 0, 7), (96, 4, 'AUR', 12, 5)):
    e.long(m+.75, x, end=True).air = hand
    e.long(m+1.25, a).ex = True
    e.line(m+.875, a, m+1.25, a)
    e.line(m+.875, 12-a, m+1.25, b)

# 68 and 70: the free arm comes back inward beside the shake.
for m, x, y in ((68.75, 0, 5), (70.75, 11, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
# 84 and 92: adjacent middle flicks are by opposite hands.
e.air(84.75, 4, 'AUR')
e.air(92.75, 4, 'AUL')

# 30 and 34: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((30, 8, 12), (34, 0, 4)):
    e.line(m, x, m+0.25, y)
# 60-64 and 100-104: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((60, 11), (64, 0), (100, 0), (104, 11)):
    e.line(m, x, m+0.25, x)
# 62-66 and 102-106: bring each raised hand back on its next tap after
# the gap.
for m, x, y in ((62.625, 11, 12), (66.625, 0, 0), (102.625, 0, 0), (106.625, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 271, 29)
