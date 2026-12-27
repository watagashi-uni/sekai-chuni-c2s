"""初音ミクの激唱 EXPERT"""
from song import *
e = start()
# 37 and 63-66: one hand lifts while the other follows a
# curve. The first two side lifts in the mirror land on
# the slide heads. Each second lift returns to the edge tap.
for m, k, end in ((37, 1, 1), (63, 1, 6), (65, 13, 8)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .5, end)
    if m != 37: e.long(m + .5, end).ex = True
for m, k in ((64, 1), (66, 13)): e.line(m, k, m + .5, k)

# 95: keep the flickering return and protect the real hit
# on the same keys a sixteenth after the release.
e.kind(95.3125, 12, 'CHR')
# 121: the full-width trill ends in a lift. Hold it through
# the silent bar and land on the first small hit on the left.
e.line(121.25, 7, 122.25, 1)

# 33 and 35: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((33.75, 0), (35.75, 12)):
    e.line(m, x, m+0.25, x)
# 46, 47 and 48: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((46.25, 0, 0), (46.5, 12, 12), (46.75, 0, 0), (47, 11, 8), (47.75, 0, 4),
                (48.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 67 and 68: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((67, 8), (67.5, 4), (68, 8), (68.5, 3)):
    e.line(m, x, m+0.25, x)
# 111-115: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((111.5, 0, 4), (112, 0, 0), (112.5, 4, 0), (113.5, 12, 8), (114, 12, 12),
                (114.5, 8, 12), (115, 8, 8)):
    e.line(m, x, m+1/3, y)
save(e, 131, 30)
