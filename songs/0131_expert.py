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
save(e, 131, 30)
