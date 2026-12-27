"""それでもいいんだよ MASTER"""
from song import *
e = start()
# 1-2: the free hand travels above the left-hand curves.
# 19: both right flicks fit the 227 ms gap between chords.
e.air(19.375, 11, 'AUR')
for m, x, b, y in ((1.375, 12, 1.75, 5), (2.375, 5, 2.5625, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)

# 6 and 10: both tips, then a single tip with an adjacent tap,
# rise together and shift left at the next chord.
e.line(6.25, 7, 6.5, 0)
e.line(6.25, 12, 6.5, 7)
e.line(10.25, 5, 10.5, 0)
e.kind(10.25, 13, 'CHR')
e.line(10.25, 13, 10.5, 12)

# 22 and 47: stagger the two arms to match the opening hits
# of each run. The paired ups at 43 land simultaneously.
for m, x, y, b, z, t in ((22.375, 0, 4, 22.6875, 8, 22.625),
                         (43.375, 5, 0, 43.625, 7, 43.625),
                         (47.375, 0, 8, 47.625, 12, 47.5625)):
    right = 7 if m == 47.375 else 12
    e.kind(m, x, 'CHR')
    e.kind(m, right, 'CHR')
    e.line(m, x, b, y)
    e.line(m, right, t, z)

# 17: keep the right hand up from the flick to the next tap while the
# left plays the run.
e.line(17, 11, 17.375, 8)
# 60 and 64: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((60.25, 0, 5), (64.25, 11, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 274, 29)
