"""Beat Eater MASTER"""
from song import *
e = start()
# 2, 4, 12 and 54: the curved tips lift to the next chord.
# Where both hands lift, land each on its own side.
for m, x, y in ((2, 6, 1), (4, 8, 13), (54, 1, 1)):
    e.line(m+1/6, x, m+.5, y)
for x, y in ((6, 1), (13, 9)):
    e.line(12+11/12, x, 13.25, y)
e.kind(54+1/6, 8, 'CHR')
e.line(54+1/6, 8, 54.5, 13)

# 27: let the outside up ring through the long rest before its
# return. The other hand's middle tap stays at the release.
e.line(27.5, 1, 28.25, 1)

# 48 and 50: the outside hand lands on the new moving strip
# while the inside hand stays up through it to the next tap.
for m, x, y, t in ((48, 13, 5, 49+1/12), (50, 1, 9, 51+1/6)):
    e.kind(m+1/6, x, 'CHR')
    e.long(m+.5, x).ex = True
    e.line(m+1/6, x, m+.5)
    e.line(m+1/6, y, t, y)

# 29-35: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.75, 12, 8), (30, 0, 4), (30.25, 12, 8), (33, 0, 4), (35, 12, 8)):
    e.line(m, x, m+1/6, y)
# 33, 35 and 41: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((33.25, 12, 8), (35.25, 0, 4), (41, 12, 8), (41.25, 0, 4)):
    e.line(m, x, m+1/6, y)
# 40: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(40+2/3, 0, 40+5/6, 4)
save(e, 156, 29)
