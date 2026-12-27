"""炉心融解 MASTER"""
from song import *
e = start()

# m39.625: Keep the source lifts on the original hits and releases.
e.air(39.625, 11, 'AUR')
e.air(39.75, 5, 'AUL')

# m22: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22, 0, 22.25)
e.line(22, 7, 22.25, 5)
e.kind(22.5, 5, 'CHR')
e.line(22.5, 5, 22.75, 5)
e.kind(22.5, 12, 'CHR')
e.line(22.5, 12, 22.75)
e.kind(24, 5, 'CHR')
e.line(24, 5, 24.25, 5)
e.kind(24, 12, 'CHR')
e.line(24, 12, 24.25)
e.kind(24.5, 0, 'CHR')
e.line(24.5, 0, 24.75, 5)
e.kind(24.5, 7, 'CHR')
e.line(24.5, 7, 24.75, 12)
e.line(26, 5, 26.25, 0)
e.line(26, 12, 26.25, 7)
e.line(26.5, 0, 26.75, 5)
e.line(26.5, 7, 26.75, 12)

# m7.3125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(7.3125, 12, 'CHR')
e.kind(13.3125, 5, 'CHR')
e.kind(27.5625, 5, 'CHR')
e.kind(35.3125, 12, 'CHR')

# 13-20: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((13.75, 0, 4), (14.25, 8, 12), (16.25, 4, 0), (18.25, 4, 4), (20.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 15 and 17: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((15.25, 12), (17.25, 0)):
    e.line(m, x, m+0.25, x)
# 49, 57, 72 and 74: sustain the releases over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((49.75, 12, 8), (57.75, 0, 4), (72.75, 3, 0), (74.75, 9, 12)):
    e.line(m, x, m+0.25, y)
# 79: carry the paired slide releases over the gap to the two new
# heads.
e.line(79.25, 0, 79.5, 0)
e.line(79.25, 8, 79.5, 8)
save(e, 179, 27)
